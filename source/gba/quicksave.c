/******************************************************************************\
**
**  This file is part of the Hades GBA Emulator, and is made available under
**  the terms of the GNU General Public License version 2.
**
**  Copyright (C) 2021-2026 - The Hades Authors
**
\******************************************************************************/

#include <string.h>
#include "gba/gba.h"

// Versioning used to ensure we are not loading a quicksave made with an
// out-of-date, incompatible version of Hades.
#define QUICKSAVE_MAGIC     "HADESQSV"
#define QUICKSAVE_VERSION   1u

// Not always true, but it's for optimization purposes so it's not a big deal
// if the page size isn't 4k.
#define PAGE_SIZE           4096u
#define PAGE_MASK           (PAGE_SIZE - 1)
#define PAGE_ALIGN(size)    ((size + PAGE_SIZE) & ~PAGE_MASK)

struct quicksave_buffer {
    uint8_t *data;
    size_t size;    // Allocated size
    size_t index;   // Read/Write index
};

static
void
quicksave_write(
    struct quicksave_buffer *buffer,
    uint8_t const *data,
    size_t length
) {
    if (buffer->index + length > buffer->size) {
        buffer->size = PAGE_ALIGN(buffer->size + length);
        buffer->data = realloc(buffer->data, buffer->size);
        hs_assert(buffer->data);
    }

    hs_assert(buffer->size >= buffer->index + length);

    memcpy(buffer->data + buffer->index, data, length);
    buffer->index += length;
}

static
bool
quicksave_read(
    struct quicksave_buffer *buffer,
    uint8_t *data,
    size_t length
) {
    if (buffer->size < buffer->index + length) {
        return true;
    }

    memcpy(data, buffer->data + buffer->index, length);
    buffer->index += length;
    return false;
}

/*
** Save the current state of the emulator in the given buffer.
*/
void
quicksave(
    struct gba *gba,
    uint8_t **data,
    size_t *size
) {
    struct quicksave_buffer buffer;
    uint64_t version;
    uint8_t *patched_rom;
    uint8_t *active_rom;
    size_t i;

    buffer.data = NULL;
    buffer.size = 0;
    buffer.index = 0;

    version = QUICKSAVE_VERSION;

    // Store the memory as if no ROM patch was applied, since `patched_rom` is a heap pointer.
    // Patches are re-applied after a quickload.
    patched_rom = gba->memory.patched_rom;
    active_rom = gba->memory.active_rom;
    gba->memory.patched_rom = NULL;
    gba->memory.active_rom = NULL;

    quicksave_write(&buffer, (uint8_t *)QUICKSAVE_MAGIC, sizeof(uint64_t));
    quicksave_write(&buffer, (uint8_t *)&version, sizeof(uint64_t));

    quicksave_write(&buffer, (uint8_t *)&gba->core, sizeof(gba->core));
    quicksave_write(&buffer, (uint8_t *)&gba->memory, sizeof(gba->memory));
    quicksave_write(&buffer, (uint8_t *)&gba->io, sizeof(gba->io));
    quicksave_write(&buffer, (uint8_t *)&gba->ppu, sizeof(gba->ppu));
    quicksave_write(&buffer, (uint8_t *)&gba->gpio, sizeof(gba->gpio));
    quicksave_write(&buffer, (uint8_t *)&gba->apu, sizeof(gba->apu));
    quicksave_write(&buffer, (uint8_t *)&gba->scheduler.cycles, sizeof(uint64_t));
    quicksave_write(&buffer, (uint8_t *)&gba->scheduler.next_event, sizeof(uint64_t));
    quicksave_write(&buffer, (uint8_t *)&gba->scheduler.events_size, sizeof(size_t));

    // Serialize the scheduler's event list
    for (i = 0; i < gba->scheduler.events_size; ++i) {
        struct scheduler_event *event;

        event = gba->scheduler.events + i;
        quicksave_write(&buffer, (uint8_t *)&event->kind, sizeof(enum sched_event_kind));
        quicksave_write(&buffer, (uint8_t *)&event->active, sizeof(bool));
        quicksave_write(&buffer, (uint8_t *)&event->repeat, sizeof(bool));
        quicksave_write(&buffer, (uint8_t *)&event->at, sizeof(uint64_t));
        quicksave_write(&buffer, (uint8_t *)&event->period, sizeof(uint64_t));
        quicksave_write(&buffer, (uint8_t *)&event->args, sizeof(struct event_args));
    }

    *data = buffer.data;
    *size = buffer.index;

    gba->memory.patched_rom = patched_rom;
    gba->memory.active_rom = active_rom;
}

/*
** Load a new state for the emulator from the given save state.
*/
enum quickload_status
quickload(
    struct gba *gba,
    uint8_t *data,
    size_t size
) {
    struct quicksave_buffer buffer;
    char magic[array_length(QUICKSAVE_MAGIC)];
    uint64_t version;
    size_t i;

    buffer.data = data;
    buffer.size = size;
    buffer.index = 0;

    memset(magic, 0, sizeof(magic));
    version = 0;

    // Magic check
    if (
        quicksave_read(&buffer, (uint8_t *)&magic, sizeof(uint64_t))
        || quicksave_read(&buffer, (uint8_t *)&version, sizeof(uint64_t))
        || strncmp(magic, QUICKSAVE_MAGIC, sizeof(uint64_t))
    ) {
        return QUICKLOAD_ERR_INVALID;
    }

    // Version check
    if (version != QUICKSAVE_VERSION) {
        return QUICKLOAD_ERR_VERSION;
    }

    // The ROM patches are re-applied once the save state is loaded.
    free(gba->memory.patched_rom);
    gba->memory.patched_rom = NULL;
    gba->memory.active_rom = gba->memory.unpatched_rom;

    free(gba->scheduler.events);
    gba->scheduler.events = NULL;
    gba->scheduler.events_size = 0;

    free(gba->scheduler.minheap);
    gba->scheduler.minheap = NULL;
    gba->scheduler.minheap_size = 0;
    gba->scheduler.minheap_capacity = 0;

    if (
           quicksave_read(&buffer, (uint8_t *)&gba->core, sizeof(gba->core))
        || quicksave_read(&buffer, (uint8_t *)&gba->memory, sizeof(gba->memory))
        || quicksave_read(&buffer, (uint8_t *)&gba->io, sizeof(gba->io))
        || quicksave_read(&buffer, (uint8_t *)&gba->ppu, sizeof(gba->ppu))
        || quicksave_read(&buffer, (uint8_t *)&gba->gpio, sizeof(gba->gpio))
        || quicksave_read(&buffer, (uint8_t *)&gba->apu, sizeof(gba->apu))
        || quicksave_read(&buffer, (uint8_t *)&gba->scheduler.cycles, sizeof(uint64_t))
        || quicksave_read(&buffer, (uint8_t *)&gba->scheduler.next_event, sizeof(uint64_t))
        || quicksave_read(&buffer, (uint8_t *)&gba->scheduler.events_size, sizeof(size_t))
    ) {
        goto corrupted;
    }

    gba->scheduler.events = calloc(gba->scheduler.events_size, sizeof(struct scheduler_event));
    hs_assert(gba->scheduler.events);

    // Serialize the scheduler's event list
    for (i = 0; i < gba->scheduler.events_size; ++i) {
        struct scheduler_event *event;

        event = &gba->scheduler.events[i];
        if (
               quicksave_read(&buffer, (uint8_t *)&event->kind, sizeof(enum sched_event_kind))
            || quicksave_read(&buffer, (uint8_t *)&event->active, sizeof(bool))
            || quicksave_read(&buffer, (uint8_t *)&event->repeat, sizeof(bool))
            || quicksave_read(&buffer, (uint8_t *)&event->at, sizeof(uint64_t))
            || quicksave_read(&buffer, (uint8_t *)&event->period, sizeof(uint64_t))
            || quicksave_read(&buffer, (uint8_t *)&event->args, sizeof(struct event_args))
        ) {
            goto corrupted;
        }
    }

    sched_minheap_rebuild(gba);

    gba->idle_loop.first_visit = true;

    gba->memory.patched_rom = NULL;
    gba->memory.active_rom = gba->memory.unpatched_rom;
    mem_refresh_rom_patches(gba);

    return QUICKLOAD_OK;

corrupted:
    gba->memory.patched_rom = NULL;
    gba->memory.active_rom = gba->memory.unpatched_rom;

    return QUICKLOAD_ERR_CORRUPTED;
}
