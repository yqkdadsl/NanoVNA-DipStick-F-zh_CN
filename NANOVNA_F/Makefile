# DipStick for the original NanoVNA-F (STM32F103VE): hardware check build. It starts, draws one screen
# and reports what it finds. It does not measure and it never writes to the unit's flash.
# NEVER RUN ON A REAL UNIT YET. Bare metal: needs only arm-none-eabi-gcc.
#   make -> build/NanoVNA-F_DipStick-check-$(VERSION).bin
# To try it: rename the file to update.bin, power on holding the middle key, copy it to the drive that
# appears, power off and on. To go back: the same with the stock update.bin and update.all.
CC      = arm-none-eabi-gcc
OBJCOPY = arm-none-eabi-objcopy
SIZE    = arm-none-eabi-size
VERSION = 1
DEFS    = -DDT_FV2_REVC -DDT_F1 -DF_CHECK_VERSION=\"$(VERSION)\"
CFLAGS  = -mcpu=cortex-m3 -mthumb -O2 -ffunction-sections -fdata-sections -fno-strict-aliasing \
          -Wall -Wextra -Wno-unused-parameter -Wno-unused-function -Wno-unused-variable -std=gnu11 $(DEFS) \
          -I. -I../NANOVNA_F_V2 -I.. -I../vna_modules
LDFLAGS = -T link.ld -nostartfiles -Wl,--gc-sections -specs=nano.specs -specs=nosys.specs
SRCS    = check.c ../NANOVNA_F_V2/hw.c ../NANOVNA_F_V2/startup.c ../NANOVNA_F_V2/dt_fonts_x15.c
OUT     = build/NanoVNA-F_DipStick-check-$(VERSION)

# The DipStick build itself (experimental, never run on a unit): make dipstick
DS_VERSION = V0.2.1-zh
DS_DEFS  = -DDT_V2 -DDT_FV2 -DDT_SCALE2=3 -DDT_FV2_REVC -DDT_F1 -DDT_CJK
DS_SRCS  = ../NANOVNA_F_V2/dipstick.c ../NANOVNA_F_V2/hw.c rf_f1.c si5351_f.c aic3204_f.c ../NANOVNA_F_V2/startup.c \
           ../NANOVNA_F_V2/dt_fonts_x15.c ../vna_modules/dt_screens.c ../vna_modules/dt_gfx.c \
           ../vna_modules/dt_cjk.c ../NANOVNA_F_V2/dt_fonts_cjk20.c ../NANOVNA_F_V2/dt_fonts_cjk40.c
DS_OUT   = build/NanoVNA-F_DipStick-$(DS_VERSION)
# -Os, not the shared -O2: the CJK text path (dt_cjk.c plus the UTF-8 branches in
# hw.c / dt_gfx.c / dt_screens.c) costs about 20 KB at -O2, which pushes the image
# past what the original NanoVNA-F bootloader accepts for update.bin (~160 KB).
# -Os keeps the same firmware and the same measurement behaviour in ~157 KB.
# Nothing else changes: hardware, calibration, RF and the link script are upstream's.
DS_CFLAGS = $(filter-out $(DEFS) -O2,$(CFLAGS)) -Os $(DS_DEFS) -DDT_CJK40

# The hardware probe (weak pulls on the unused pins, shows what holds or moves them, and the battery pin): make probe
PR_VERSION = 3
PR_SRCS  = probe.c ../NANOVNA_F_V2/hw.c ../NANOVNA_F_V2/startup.c ../NANOVNA_F_V2/dt_fonts_x15.c
PR_OUT   = build/NanoVNA-F_DipStick-probe-$(PR_VERSION)

# The start test (says with the buzzer and the light how far a unit gets, then tries the screen three ways): make start
ST_VERSION = 1
ST_SRCS  = start.c ../NANOVNA_F_V2/hw.c ../NANOVNA_F_V2/startup.c ../NANOVNA_F_V2/dt_fonts_x15.c
ST_OUT   = build/NanoVNA-F_DipStick-start-test-$(ST_VERSION)
start: $(ST_OUT).bin
$(ST_OUT).elf: $(ST_SRCS) ../NANOVNA_F_V2/hw.h link.ld
	@mkdir -p build
	$(CC) $(CFLAGS) -DF_START_VERSION=\"$(ST_VERSION)\" $(LDFLAGS) -o $@ $(ST_SRCS)
$(ST_OUT).bin: $(ST_OUT).elf
	$(OBJCOPY) -O binary $< $@
	$(SIZE) $<

.PHONY: all dipstick probe start clean
all: $(OUT).bin
dipstick: $(DS_OUT).bin
	@python3 ../tools/check_chars.py
probe: $(PR_OUT).bin
$(PR_OUT).elf: $(PR_SRCS) ../NANOVNA_F_V2/hw.h link.ld
	@mkdir -p build
	$(CC) $(CFLAGS) -DF_PROBE_VERSION=\"$(PR_VERSION)\" $(LDFLAGS) -o $@ $(PR_SRCS)
$(PR_OUT).bin: $(PR_OUT).elf
	$(OBJCOPY) -O binary $< $@
	$(SIZE) $<
$(DS_OUT).elf: $(DS_SRCS) f_shim.h si5351_f.h ../NANOVNA_F_V2/hw.h ../NANOVNA_F_V2/rf.h ../NANOVNA_F_V2/link_revc.ld ../vna_modules/dt_ui.c ../vna_modules/dt_analyzer.c
	@mkdir -p build
	$(CC) $(DS_CFLAGS) -T ../NANOVNA_F_V2/link_revc.ld -nostartfiles -Wl,--gc-sections -specs=nano.specs -specs=nosys.specs -o $@ $(DS_SRCS) -lm
$(DS_OUT).bin: $(DS_OUT).elf
	$(OBJCOPY) -O binary $< $@
	$(SIZE) $<
	# Size gate: the original NanoVNA-F bootloader accepts update.bin up to
	# 163840 bytes (160 KB). Larger builds are rejected at flash time, so fail
	# the build here instead of shipping an image the unit will not take.
	@sz=$$(stat -c %s $@); 	if [ "$$sz" -gt 163840 ]; then 		echo "NanoVNA-F size gate: $$sz bytes > 163840 (160 KB bootloader limit)"; 		echo "  shrink the image or drop a character from the CJK fonts"; 		exit 1; 	fi; 	echo "NanoVNA-F size gate: $$sz bytes <= 163840 (160 KB), $$((163840 - sz)) bytes free"
$(OUT).elf: $(SRCS) ../NANOVNA_F_V2/hw.h link.ld
	@mkdir -p build
	$(CC) $(CFLAGS) $(LDFLAGS) -o $@ $(SRCS)
$(OUT).bin: $(OUT).elf
	$(OBJCOPY) -O binary $< $@
	$(SIZE) $<
clean:
	rm -rf build
