package org.example.hardware.experiments;

import org.jgrapht.Graph;
import org.jgrapht.graph.Multigraph;
import com.google.common.graph.MutableNetwork;
import com.google.common.graph.NetworkBuilder;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

record NetEdge(String netName) {
}

public class Circuit1AnalysisApp {
    private static final Logger LOGGER = LoggerFactory.getLogger(Circuit1AnalysisApp.class);

    private Circuit1AnalysisApp() {
    }

    static void main() {
        runWithJGraphT();
        runWithGuava();
    }

    private static void runWithJGraphT() {
        final Graph<String, NetEdge> graph = new Multigraph<>(NetEdge.class);
        graph.addVertex("BT1");
        graph.addVertex("R1");

        // Parsed from <net name="Net-(BT1-+)"> and <net name="Net-(BT1--)">
        graph.addEdge("BT1", "R1", new NetEdge("Net-(BT1-+)"));
        graph.addEdge("BT1", "R1", new NetEdge("Net-(BT1--)"));
        LOGGER.info("Edges between BT1 and R1: {}", graph.getAllEdges("BT1", "R1"));
    }

    private static void runWithGuava() {
        final MutableNetwork<String, String> netGraph = NetworkBuilder.undirected()
                .allowsParallelEdges(true)
                .build();

        netGraph.addNode("BT1");
        netGraph.addNode("R1");

        netGraph.addEdge("BT1", "R1", "Net-(BT1-+)");
        netGraph.addEdge("BT1", "R1", "Net-(BT1--)");

        LOGGER.info("Incident edges on R1: {}", netGraph.incidentEdges("R1"));
    }
}
