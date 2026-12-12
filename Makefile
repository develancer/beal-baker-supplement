JOBS ?= 4
WORK_ARG = $(if $(WORK),--work "$(WORK)")

.PHONY: audit regressions formal transcripts reduction septic fourth eleventh eleventh-bands source-345 verify reproduce
audit:
	python3 -B verify.py --quick

regressions:
	python3 -B verify.py --regressions

formal:
	./formal/check.sh

transcripts:
	python3 -B reduction/streams.py

source-345:
	python3 -B verify.py --source-345

reduction septic fourth eleventh:
	python3 -B verify.py --section $@ --jobs $(JOBS) $(WORK_ARG)

eleventh-bands:
	python3 -B verify.py --eleventh-bands --jobs $(JOBS) $(WORK_ARG)

verify:
	python3 -B verify.py --replay --jobs $(JOBS) $(WORK_ARG)

reproduce:
	python3 -B verify.py --replay --fresh-searches --jobs $(JOBS) $(WORK_ARG)
