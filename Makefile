JOBS ?= 4
WORK_ARG = $(if $(WORK),--work "$(WORK)")

.PHONY: audit regressions formal septic eleventh-bands source-345 verify reproduce
audit:
	python3 -B verify.py --quick

regressions:
	python3 -B verify.py --regressions

formal:
	./formal/check.sh

source-345:
	python3 -B verify.py --source-345

septic:
	python3 -B verify.py --septic --jobs $(JOBS) $(WORK_ARG)

eleventh-bands:
	python3 -B verify.py --eleventh-bands --jobs $(JOBS) $(WORK_ARG)

verify:
	python3 -B verify.py --replay --jobs $(JOBS) $(WORK_ARG)

reproduce:
	python3 -B verify.py --replay --fresh-searches --jobs $(JOBS) $(WORK_ARG)
