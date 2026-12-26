
UI_FILES = $(wildcard *.ui)

all: $(UI_FILES:.ui=.py)

clean:
	$(RM) -vf *BA.py
	$(RM) -vf *.pyc

%.py: %.ui
	pyuic6 -o $*.py $<
