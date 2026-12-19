OUT := build/$(PROFILE)
SCRIPT := platform/tha6206/linker/THA6206.ld
include $(OUT)/sources.mk
TOOLCHAIN ?= clang
CPU := -mcpu=cortex-r52 -marm -mfpu=fp-armv8 -mfloat-abi=hard
TARGET := --target=armv8r-none-eabi -march=armv8-r $(CPU)
ifeq ($(TOOLCHAIN),hightec)
ifeq ($(strip $(HIGHTEC_DIR)),)
$(error Set HIGHTEC_DIR to the installed HighTec ARM toolchain directory)
endif
CLANG ?= $(HIGHTEC_DIR)/bin/clang.exe
CROSS ?= $(HIGHTEC_DIR)/bin/aarch32-
LLD ?= $(HIGHTEC_DIR)/bin/ld.lld.exe
SYSROOT := $(HIGHTEC_DIR)/arm
HIGHTEC_LIB := $(HIGHTEC_DIR)/arm/lib/v8-r/thumb/vfpv4/hard/sp_d16
LIBS := $(HIGHTEC_LIB)/libclang_rt.builtins.a $(HIGHTEC_LIB)/noexcept/libdnk.a
else ifeq ($(TOOLCHAIN),clang)
CLANG ?= clang
CROSS ?= arm-none-eabi-
GCC := $(CROSS)gcc
LLD ?= $(shell command -v ld.lld || echo "$$(rustc --print sysroot)/lib/rustlib/$$(rustc -vV | awk '/^host:/{print $$2}')/bin/gcc-ld/ld.lld")
SYSROOT := $(shell $(GCC) -print-sysroot)
LIBS := $(foreach lib,m c_nano gcc nosys,$(shell $(GCC) $(CPU) -print-file-name=lib$(lib).a))
else
$(error Unsupported TOOLCHAIN $(TOOLCHAIN))
endif
DEFS := -DBRS_PLATFORM_ARM -DBRS_COMP_LLVMHIGHTEC -DTHA6_THA6206 -D__HIGHTEC__
ifeq ($(PROFILE),full)
EXTRA_HEADERS := $(shell cat config/full-includes.txt)
endif
INCS := $(addprefix -I,$(shell cat config/includes.txt) $(EXTRA_HEADERS) $(GEN_INCLUDES))
FLAGS := $(TARGET) $(DEFS) $(INCS) -isystem $(SYSROOT)/include -g -MMD -MP
CFLAGS := -std=gnu99 -O2 -Wall
# Only these legacy application units require pre-Clang-21 diagnostic behavior.
$(OUT)/obj/BrsMain.o $(OUT)/obj/UserFunctions.o: CFLAGS += -Wno-error=implicit-function-declaration
$(OUT)/obj/Cdd_E2E.o: CFLAGS += -Wno-error=incompatible-pointer-types
$(OUT)/obj/McuIocCore1Component.o: CFLAGS += -Wno-error=implicit-int
$(OUT)/obj/McuOptCapabilityComponent.o: CFLAGS += -Wno-error=parentheses -Wno-error=implicit-function-declaration
OBJECTS := $(addprefix $(OUT)/obj/,$(addsuffix .o,$(basename $(notdir $(SOURCES)))))
.DELETE_ON_ERROR:
.PHONY: firmware
firmware: $(OUT)/TestSuit.hex
	@"$(CROSS)size" $(OUT)/TestSuit.elf
$(OUT)/TestSuit.hex: $(OUT)/TestSuit.elf
	@"$(CROSS)objcopy" -O ihex $< $@
$(OUT)/TestSuit.elf: $(OBJECTS) $(SCRIPT) $(OUT)/objects.rsp
	@test ! -s reports/$(PROFILE)/missing-sources.txt || { cat reports/$(PROFILE)/missing-sources.txt; exit 1; }
	@echo "Linking $@"
	@"$(LLD)" -T $(SCRIPT) --entry=intvect_CoreExceptions --Map=$(OUT)/TestSuit.map -o $@ @$(OUT)/objects.rsp --start-group $(LIBS) --end-group
$(OUT)/obj:
	@mkdir -p $@
# The application has two RdcOperate.c files. Always use the original response-file path.
define compile_unit
$(OUT)/obj/$(basename $(notdir $(1))).o: $(1) config/arm.mk config/includes.txt $(OUT)/sources.mk | $(OUT)/obj
	@"$$(CLANG)" $$(FLAGS) $(if $(filter %.asm,$(1)),-x assembler-with-cpp,$$(CFLAGS)) -c $(1) -o $$@ 2>$$@.log || { cat $$@.log; exit 1; }
endef
$(foreach s,$(SOURCES),$(eval $(call compile_unit,$(s))))
-include $(OBJECTS:.o=.d)
