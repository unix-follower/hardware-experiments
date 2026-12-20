#pragma once

#include <boost/graph/adjacency_list.hpp>
#include <iostream>
#include <string>
#include <utility>

namespace app {
struct Vertex {
  std::string ref;
  std::string value;
};

struct Edge {
  std::string netName;
};

using CircuitGraph =
    boost::adjacency_list<boost::listS, // OutEdgeList (listS permits parallel
                                        // edges)
                          boost::vecS,  // VertexList
                          boost::undirectedS, Vertex, Edge>;

void analyzeGraph();
} // namespace app
