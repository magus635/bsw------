# GNU Make 3.81+. Run from this directory.
PYTHON ?= python3
TOOLCHAIN ?= clang
ifeq ($(TOOLCHAIN),hightec)
CROSS ?= $(HIGHTEC_DIR)/bin/aarch32-
else
CROSS ?= arm-none-eabi-
endif
GEN_SRC ?= $(HOME)/Desktop/test3/StartApplication1/gen
.DEFAULT_GOAL := integrated
.PHONY: all integrated startup reference full windows help check clean refresh audit
all: integrated
integrated startup reference full:
	@mkdir -p reports/$@
	@echo 'PENDING' > reports/$@/result.txt
	@$(PYTHON) tools/stage.py $@
	@status=0; $(MAKE) --no-print-directory -k -f config/arm.mk PROFILE=$@ firmware > reports/$@/build.log 2>&1 || status=$$?; \
	  tail -n 6 reports/$@/build.log; \
	  $(PYTHON) tools/verify.py $@ $$status "$(CROSS)"
check: reference startup integrated
	@cmp build/reference/TestSuit.hex build/startup/TestSuit.hex && echo 'Startup HEX matches local reference.'
windows:
	@$(MAKE) --no-print-directory TOOLCHAIN=hightec integrated
audit:
	@$(PYTHON) tools/audit.py
refresh:
	@$(PYTHON) tools/refresh.py "$(GEN_SRC)"
clean:
	@$(PYTHON) -c "from pathlib import Path; import shutil; [shutil.rmtree(p) for p in (Path('build')/n for n in ('integrated','reference','startup','full')) if p.is_dir()]"
help:
	@echo 'make -j6 [integrated|startup|reference|check|full]  |  make windows HIGHTEC_DIR=...  |  make refresh GEN_SRC=...  |  make clean'
