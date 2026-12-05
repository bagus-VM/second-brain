CXX=g++
CXXFLAGS=-Wall -O3

.PHONY: all clean
all: interp interp.debug

interp: interp-solution.cc
	$(CXX) $(CXXFLAGS) -o $@ $<

interp.debug: interp-solution.cc
	$(CXX) $(CXXFLAGS) -DDEBUG -o $@ $<

clean:
	rm -f interp interp.debug