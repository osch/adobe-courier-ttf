# Adobe Courier (TTF) - reproducible build from the X.Org BDF sources.
#
# Targets:
#   make            Build all .ttf files into fonts/ (default).
#   make fonts      Same as above.
#   make deps       Create .venv and install the pinned dependencies.
#   make verify     Build into a temporary dir and compare against fonts/.
#   make clean      Remove generated .ttf files.
#   make distclean  Also remove the virtual environment.

PYTHON ?= python3
VENV   := .venv
PIP    := $(VENV)/bin/pip
PY     := $(VENV)/bin/python

SOURCES := sources
OUT     := fonts

.PHONY: all fonts deps verify clean distclean

all: fonts

# Ensure the virtual environment exists and the pinned dependencies are
# installed. pip is invoked via "python -m pip" (more robust than the pip
# script) and bootstrapped with ensurepip if the venv was created without it.
# pip is idempotent, so this is cheap when already up to date and self-healing
# when a pre-existing .venv is incomplete.
deps:
	test -d $(VENV) || $(PYTHON) -m venv $(VENV)
	$(PY) -m pip --version >/dev/null 2>&1 || $(PY) -m ensurepip --upgrade
	$(PY) -m pip install --quiet --upgrade pip
	$(PY) -m pip install --quiet -r requirements.txt
	$(PY) -c "import fontTools, bdflib"

fonts: deps
	$(PY) scripts/bdf2ttf.py --sources $(SOURCES) --out $(OUT)

verify: deps
	rm -rf build/verify
	$(PY) scripts/bdf2ttf.py --sources $(SOURCES) --out build/verify
	@echo "Comparing build/verify against $(OUT) ..."
	@diff -rq build/verify $(OUT) && echo "OK: rebuilt fonts are byte-identical."

clean:
	rm -f $(OUT)/*.ttf
	rm -rf build

distclean: clean
	rm -rf $(VENV)
