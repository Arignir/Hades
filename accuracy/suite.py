from enum import Enum
from typing import List

from rom import Rom
from cheat import Cheat, CheatKind
from test import Test


class TestRoms(Enum):
    JSMOLKA_ARM = Rom('jsmolka-arm', 'https://raw.githubusercontent.com/jsmolka/gba-tests/master/arm/arm.gba')
    JSMOLKA_BIOS = Rom('jsmolka-bios', 'https://raw.githubusercontent.com/jsmolka/gba-tests/master/bios/bios.gba')
    JSMOLKA_MEMORY = Rom('jsmolka-memory', 'https://raw.githubusercontent.com/jsmolka/gba-tests/master/memory/memory.gba')
    JSMOLKA_NES = Rom('jsmolka-nes', 'https://raw.githubusercontent.com/jsmolka/gba-tests/master/nes/nes.gba')
    JSMOLKA_THUMB = Rom('jsmolka-thumb', 'https://raw.githubusercontent.com/jsmolka/gba-tests/master/thumb/thumb.gba')
    JSMOLKA_UNSAFE = Rom('jsmolka-unsafe', 'https://raw.githubusercontent.com/jsmolka/gba-tests/master/unsafe/unsafe.gba')
    JSMOLKA_SAVE_FLASH64 = Rom('jsmolka-save-flash64', 'https://raw.githubusercontent.com/jsmolka/gba-tests/master/save/flash64.gba')
    JSMOLKA_SAVE_FLASH128 = Rom('jsmolka-save-flash128', 'https://raw.githubusercontent.com/jsmolka/gba-tests/master/save/flash128.gba')
    JSMOLKA_SAVE_NONE = Rom('jsmolka-save-none', 'https://raw.githubusercontent.com/jsmolka/gba-tests/master/save/none.gba')
    JSMOLKA_SAVE_SRAM = Rom('jsmolka-save-sram', 'https://raw.githubusercontent.com/jsmolka/gba-tests/master/save/sram.gba')

    MGBA_SUITE = Rom('mgba-suite', 'https://s3.amazonaws.com/mgba/suite-latest.zip')

    HADES_DMA_START_DELAY = Rom('hades-dma-start-delay', 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/roms/dma-start-delay.gba')
    HADES_DMA_LATCH = Rom('hades-dma-latch', 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/roms/dma-latch.gba')
    HADES_BIOS_OPENBUS = Rom('hades-bios-openbus', 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/roms/bios-openbus.gba')
    HADES_TIMER_BASIC = Rom('hades-timer-basic', 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/roms/timer-basic.gba')
    HADES_CHEAT_CODEBREAKER_BASIC = Rom('hades-cheat-codebreaker-basic', 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/roms/cheat-codebreaker-basic.gba')
    HADES_CHEAT_CODEBREAKER_ADVANCE = Rom('hades-cheat-codebreaker-advance', 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/roms/cheat-codebreaker-advance.gba')
    HADES_CHEAT_GAMESHARK_BASIC = Rom('hades-cheat-gameshark-basic', 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/roms/cheat-gameshark-basic.gba')
    HADES_CHEAT_GAMESHARK_ADVANCE = Rom('hades-cheat-gameshark-advance', 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/roms/cheat-gameshark-advance.gba')
    HADES_CHEAT_PARV3_BASIC = Rom('hades-cheat-parv3-basic', 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/roms/cheat-parv3-basic.gba')
    HADES_CHEAT_PARV3_ADVANCE = Rom('hades-cheat-parv3-advance', 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/roms/cheat-parv3-advance.gba')

    NBA_DMA_START_DELAY = Rom('nba-dma-start-delay', 'https://codeberg.org/nba-emu/hw-test/raw/branch/master/dma/start-delay/start-delay.gba')
    NBA_DMA_LATCH = Rom('nba-dma-latch', 'https://codeberg.org/nba-emu/hw-test/raw/branch/master/dma/latch/latch.gba')
    NBA_TIMER_RELOAD = Rom('nba-timer-reload', 'https://codeberg.org/nba-emu/hw-test/raw/branch/master/timer/reload/reload.gba')
    NBA_TIMER_START_STOP = Rom('nba-timer-start-stop', 'https://codeberg.org/nba-emu/hw-test/raw/branch/master/timer/start-stop/start-stop.gba')
    NBA_IRQ_DELAY = Rom('nba-irq-delay', 'https://codeberg.org/nba-emu/hw-test/raw/branch/master/irq/irq-delay/irq-delay.gba')

    AGS = Rom('ags', None)

    AGBEEG = Rom('agbeeg', 'https://github.com/zaydlang/AGBEEG-Aging-Cartridge/releases/download/v0.0.2/AGBEEG_AGING_CARTRIDGE.gba')


class TestCheats(Enum):
    HADES_CHEAT_CODEBREAKER_BASIC = Cheat('hades-cheat-codebreaker-basic', CheatKind.CODEBREAKER, 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/cheat/cheat-codebreaker-basic.hex')
    HADES_CHEAT_CODEBREAKER_ADVANCE = Cheat('hades-cheat-codebreaker-advance', CheatKind.CODEBREAKER, 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/cheat/cheat-codebreaker-advance.hex')
    HADES_CHEAT_GAMESHARK_BASIC = Cheat('hades-cheat-gameshark-basic', CheatKind.GAMESHARK, 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/cheat/cheat-gameshark-basic.encrypted.hex')
    HADES_CHEAT_GAMESHARK_ADVANCE = Cheat('hades-cheat-gameshark-advance', CheatKind.GAMESHARK, 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/cheat/cheat-gameshark-advance.encrypted.hex')
    HADES_CHEAT_PARV3_BASIC = Cheat('hades-cheat-parv3-basic', CheatKind.PARV3, 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/cheat/cheat-parv3-basic.encrypted.hex')
    HADES_CHEAT_PARV3_ADVANCE = Cheat('hades-cheat-parv3-advance', CheatKind.PARV3, 'https://raw.githubusercontent.com/Arignir/Hades-Tests/master/cheat/cheat-parv3-advance.encrypted.hex')


TESTS_SUITE: List[Test] = [

    # Jsmolka's test roms
    # https://github.com/jsmolka/gba-tests
    Test(
        name="Jsmolka - arm.gba",
        rom=TestRoms.JSMOLKA_ARM.value,
        code='''
            frame 7
            screenshot ./.tests_screenshots/jsmolka_arm.png
        ''',
        screenshots=['jsmolka_arm.png'],
    ),
    Test(
        name="Jsmolka - bios.gba",
        rom=TestRoms.JSMOLKA_BIOS.value,
        code='''
            frame 7
            screenshot ./.tests_screenshots/jsmolka_bios.png
        ''',
        screenshots=['jsmolka_bios.png'],
    ),
    Test(
        name="Jsmolka - memory.gba",
        rom=TestRoms.JSMOLKA_MEMORY.value,
        code='''
            frame 7
            screenshot ./.tests_screenshots/jsmolka_memory.png
        ''',
        screenshots=['jsmolka_memory.png'],
    ),
    Test(
        name="Jsmolka - nes.gba",
        rom=TestRoms.JSMOLKA_NES.value,
        code='''
            frame 7
            screenshot ./.tests_screenshots/jsmolka_nes.png
        ''',
        screenshots=['jsmolka_nes.png'],
    ),
    Test(
        name="Jsmolka - thumb.gba",
        rom=TestRoms.JSMOLKA_THUMB.value,
        code='''
            frame 7
            screenshot ./.tests_screenshots/jsmolka_thumb.png
        ''',
        screenshots=['jsmolka_thumb.png'],
    ),
    Test(
        name="Jsmolka - unsafe.gba",
        rom=TestRoms.JSMOLKA_UNSAFE.value,
        code='''
            frame 7
            screenshot ./.tests_screenshots/jsmolka_unsafe.png
        ''',
        screenshots=['jsmolka_unsafe.png'],
    ),
    Test(
        name="Jsmolka - save/sram.gba",
        rom=TestRoms.JSMOLKA_SAVE_SRAM.value,
        code='''
            frame 7
            screenshot ./.tests_screenshots/jsmolka_sram.png
        ''',
        screenshots=['jsmolka_sram.png'],
    ),
    Test(
        name="Jsmolka - save/none.gba",
        rom=TestRoms.JSMOLKA_SAVE_NONE.value,
        code='''
            frame 7
            screenshot ./.tests_screenshots/jsmolka_none.png
        ''',
        screenshots=['jsmolka_none.png'],
    ),
    Test(
        name="Jsmolka - save/flash64.gba",
        rom=TestRoms.JSMOLKA_SAVE_FLASH64.value,
        code='''
            frame 77
            screenshot ./.tests_screenshots/jsmolka_flash64.png
        ''',
        screenshots=['jsmolka_flash64.png'],
    ),
    Test(
        name="Jsmolka - save/flash128.gba",
        rom=TestRoms.JSMOLKA_SAVE_FLASH128.value,
        code='''
            frame 77
            screenshot ./.tests_screenshots/jsmolka_flash128.png
        ''',
        screenshots=['jsmolka_flash128.png'],
    ),

    # mGBA suite
    # https://github.com/mgba-emu/suite
    Test(
        name="mGBA Suite - Memory",
        rom=TestRoms.MGBA_SUITE.value,
        code='''
            key a true
            frame 15
            key a false
            frame 150

            screenshot ./.tests_screenshots/mgba_suite_memory.png
        ''',
        screenshots=['mgba_suite_memory.png'],
    ),
    Test(
        name="mGBA Suite - IO",
        rom=TestRoms.MGBA_SUITE.value,
        code='''
            key down true
            frame 15
            key down false
            key a true
            frame 15
            key a false
            frame 75

            screenshot ./.tests_screenshots/mgba_suite_io.png
        ''',
        screenshots=['mgba_suite_io.png'],
    ),
    Test(
        name="mGBA Suite - Timing",  # NOTE: Only passing 2006/2020 tests for now.
        rom=TestRoms.MGBA_SUITE.value,
        code='''
            key down true
            frame 30
            key down false
            key a true
            frame 15
            key a false
            frame 200

            screenshot ./.tests_screenshots/mgba_suite_timing.png
        ''',
        screenshots=['mgba_suite_timing.png'],
    ),
    Test(
        name="mGBA Suite - Timer Count-Up",  # NOTE: Only passing 513/936 tests for now.
        rom=TestRoms.MGBA_SUITE.value,
        code='''
            key down true
            frame 35
            key down false
            key a true
            frame 20
            key a false
            frame 145

            screenshot ./.tests_screenshots/mgba_suite_timer_count_up.png
        ''',
        screenshots=['mgba_suite_timer_count_up.png'],
    ),
    Test(
        name="mGBA Suite - Timer IRQ",
        rom=TestRoms.MGBA_SUITE.value,
        code='''
            key down true
            frame 40
            key down false
            key a true
            frame 15
            key a false

            screenshot ./.tests_screenshots/mgba_suite_timer_irq.png
        ''',
        screenshots=['mgba_suite_timer_irq.png'],
    ),
    Test(
        name="mGBA Suite - Shifter",
        rom=TestRoms.MGBA_SUITE.value,
        code='''
            key down true
            frame 50
            key down false
            key a true
            frame 20
            key a false

            screenshot ./.tests_screenshots/mgba_suite_shifter.png
        ''',
        screenshots=['mgba_suite_shifter.png'],
    ),
    Test(
        name="mGBA Suite - Carry",
        rom=TestRoms.MGBA_SUITE.value,
        code='''
            key down true
            frame 55
            key down false
            key a true
            frame 15
            key a false

            screenshot ./.tests_screenshots/mgba_suite_carry.png
        ''',
        screenshots=['mgba_suite_carry.png'],
    ),
    Test(
        name="mGBA Suite - Multiply Long",  # NOTE: Only passing 52/72 tests for now.
        rom=TestRoms.MGBA_SUITE.value,
        code='''
            key down true
            frame 60
            key down false
            key a true
            frame 20
            key a false

            screenshot ./.tests_screenshots/mgba_suite_multiply_long.png
        ''',
        screenshots=['mgba_suite_multiply_long.png'],
    ),
    Test(
        name="mGBA Suite - BIOS",
        rom=TestRoms.MGBA_SUITE.value,
        code='''
            key down true
            frame 65
            key down false
            key a true
            frame 55
            key a false

            screenshot ./.tests_screenshots/mgba_suite_bios.png
        ''',
        screenshots=['mgba_suite_bios.png'],
    ),
    Test(
        name="mGBA Suite - DMA",  # NOTE: Only passing 1156/1256 tests for now.
        rom=TestRoms.MGBA_SUITE.value,
        code='''
            key down true
            frame 70
            key down false
            key a true
            frame 15
            key a false
            frame 185

            screenshot ./.tests_screenshots/mgba_suite_dma.png
        ''',
        screenshots=['mgba_suite_dma.png'],
    ),

    # NBA Hardware Tests
    # https://github.com/nba-emu/hw-test
    Test(
        name="NBA Tests - Timer Reload",
        rom=TestRoms.NBA_TIMER_RELOAD.value,
        code='''
            frame 11

            screenshot ./.tests_screenshots/nba_timer_reload.png
        ''',
        screenshots=['nba_timer_reload.png'],
    ),
    Test(
        name="NBA Tests - Timer Start/Stop",
        rom=TestRoms.NBA_TIMER_START_STOP.value,
        code='''
            frame 11

            screenshot ./.tests_screenshots/nba_timer_start_stop.png
        ''',
        screenshots=['nba_timer_start_stop.png'],
    ),
    Test(
        name="NBA Tests - DMA Latch",
        rom=TestRoms.NBA_DMA_LATCH.value,
        code='''
            frame 11

            screenshot ./.tests_screenshots/nba_dma_latch.png
        ''',
        screenshots=['nba_dma_latch.png'],
    ),
    Test(
        name="NBA Tests - DMA Start Delay",
        rom=TestRoms.NBA_DMA_START_DELAY.value,
        code='''
            frame 11

            screenshot ./.tests_screenshots/nba_dma_start_delay.png
        ''',
        screenshots=['nba_dma_start_delay.png'],
    ),
    Test(
        name="NBA Tests - IRQ Delay",
        rom=TestRoms.NBA_IRQ_DELAY.value,
        code='''
            frame 11

            screenshot ./.tests_screenshots/nba_irq_delay.png
        ''',
        screenshots=['nba_irq_delay.png'],
    ),

    # Hades Tests
    # https://github.com/hades-emu/Hades-Tests
    Test(
        name="Hades Tests - DMA Latch",
        rom=TestRoms.HADES_DMA_LATCH.value,
        code='''
            frame 14
            screenshot ./.tests_screenshots/hades_dma_latch.png
        ''',
        screenshots=['hades_dma_latch.png'],
    ),
    Test(
        name="Hades Tests - DMA Start Delay",
        rom=TestRoms.HADES_DMA_START_DELAY.value,
        code='''
            frame 14
            screenshot ./.tests_screenshots/hades_dma_start_delay.png
        ''',
        screenshots=['hades_dma_start_delay.png'],
    ),
    Test(
        name="Hades Tests - BIOS Openbus",
        rom=TestRoms.HADES_BIOS_OPENBUS.value,
        code='''
            frame 14
            screenshot ./.tests_screenshots/hades_bios_openbus.png
        ''',
        screenshots=['hades_bios_openbus.png'],
    ),
    Test(
        name="Hades Tests - Timer Basic",
        rom=TestRoms.HADES_TIMER_BASIC.value,
        code='''
            frame 14
            screenshot ./.tests_screenshots/hades_timer_basic.png
        ''',
        screenshots=['hades_timer_basic.png'],
    ),
    Test(
        name="Hades Tests - Codebreaker Basic",
        rom=TestRoms.HADES_CHEAT_CODEBREAKER_BASIC.value,
        cheats=[TestCheats.HADES_CHEAT_CODEBREAKER_BASIC.value],
        code='''
            frame 14
            screenshot ./.tests_screenshots/hades_cheat_codebreaker_basic.png
        ''',
        screenshots=['hades_cheat_codebreaker_basic.png'],
    ),
    Test(
        name="Hades Tests - Codebreaker Advance",
        rom=TestRoms.HADES_CHEAT_CODEBREAKER_ADVANCE.value,
        cheats=[TestCheats.HADES_CHEAT_CODEBREAKER_ADVANCE.value],
        code='''
            frame 14
            key select true
            frame 7
            key select false
            frame 7
            screenshot ./.tests_screenshots/hades_cheat_codebreaker_advance.png
        ''',
        screenshots=['hades_cheat_codebreaker_advance.png'],
    ),
    Test(
        name="Hades Tests - GameShark Basic",
        rom=TestRoms.HADES_CHEAT_GAMESHARK_BASIC.value,
        cheats=[TestCheats.HADES_CHEAT_GAMESHARK_BASIC.value],
        code='''
            frame 14
            screenshot ./.tests_screenshots/hades_cheat_gameshark_basic.png
        ''',
        screenshots=['hades_cheat_gameshark_basic.png'],
    ),
    Test(
        name="Hades Tests - GameShark Advance",
        rom=TestRoms.HADES_CHEAT_GAMESHARK_ADVANCE.value,
        cheats=[TestCheats.HADES_CHEAT_GAMESHARK_ADVANCE.value],
        code='''
            frame 14
            key gs true
            frame 7
            key gs false
            frame 7
            screenshot ./.tests_screenshots/hades_cheat_gameshark_advance.png
        ''',
        screenshots=['hades_cheat_gameshark_advance.png'],
    ),
    Test(
        name="Hades Tests - PARv3 Basic",
        rom=TestRoms.HADES_CHEAT_PARV3_BASIC.value,
        cheats=[TestCheats.HADES_CHEAT_PARV3_BASIC.value],
        code='''
            frame 14
            screenshot ./.tests_screenshots/hades_cheat_parv3_basic.png
        ''',
        screenshots=['hades_cheat_parv3_basic.png'],
    ),
    Test(
        name="Hades Tests - PARv3 Advance",
        rom=TestRoms.HADES_CHEAT_PARV3_ADVANCE.value,
        cheats=[TestCheats.HADES_CHEAT_PARV3_ADVANCE.value],
        code='''
            frame 14
            key ar true
            frame 7
            key ar false
            frame 7
            screenshot ./.tests_screenshots/hades_cheat_parv3_advance.png
        ''',
        screenshots=['hades_cheat_parv3_advance.png'],
    ),

    # AGS
    Test(
        name="AGS - Aging Tests",
        rom=TestRoms.AGS.value,
        code='''
            frame 298
            screenshot ./.tests_screenshots/ags_01.png
        ''',
        screenshots=['ags_01.png'],
    ),

    # AGS
    Test(
        name="AGS - PPU Tests",
        rom=TestRoms.AGS.value,
        code='''
            key l true
            key r true
            frame 7
            key l false
            key r false
            key down true
            frame 4
            key down false
            key a true
            frame 3
            key a false
            key down true
            frame 35
            key down false
        ''' + ''.join(f'''
            key a true
            frame 5
            screenshot ./.tests_screenshots/ags_ppu_{i:02d}.png
            key a false
            frame 5
            '''
            for i in range(1, 11)
        ) + '''
            frame 115
        ''' + ''.join(f'''
            key a true
            frame 5
            screenshot ./.tests_screenshots/ags_ppu_{i:02d}.png
            key a false
            frame 5
            '''
            for i in range(11, 51)
        ),
        screenshots=[f'ags_ppu_{i:02d}.png' for i in range(1, 51)],
        skip=[10, 17, 18, 19, 20, 21, 28, 29, 30, 37, 42, 43, 44, 46, 49, 50],
    ),

    # AGBEEG
    Test(
        name="AGBEEG - Aging Tests",
        rom=TestRoms.AGBEEG.value,
        code='''
            frame 20
            screenshot ./.tests_screenshots/agbeeg.png
        ''',
        screenshots=['agbeeg.png'],
    )
]
