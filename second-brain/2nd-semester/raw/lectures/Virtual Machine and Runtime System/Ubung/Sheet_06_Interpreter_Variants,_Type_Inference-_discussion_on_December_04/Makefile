CXX=g++
CXXFLAGS=-Wall -O3

.PHONY: all
all: interp interp.debug

interp: interp.cc
	$(CXX) $(CXXFLAGS) -o $@ $<

interp.debug: interp.cc
	$(CXX) $(CXXFLAGS) -DDEBUG -o $@ $<

.PHONY: clean
clean:
	rm -f interp interp.debug
