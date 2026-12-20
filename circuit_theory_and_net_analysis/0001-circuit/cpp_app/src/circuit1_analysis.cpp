#include "./circuit1_analysis.hpp"

namespace app {
void analyzeGraph() {
  CircuitGraph graph;
  const auto battery = boost::add_vertex(Vertex{"BT1", "AAA battery holder 12V"}, graph);
  const auto resistor = boost::add_vertex(Vertex{"R1", "R=1kΩ"}, graph);

  boost::add_edge(battery, resistor, Edge{"Net-(BT1-+)"}, graph);
  boost::add_edge(battery, resistor, Edge{"Net-(BT1--)"}, graph);

  std::cout << "Vertices: " << boost::num_vertices(graph)
            << ", Edges: " << boost::num_edges(graph) << "\n";
}
} // namespace app
