import "./style.css"

import cytoscape from "cytoscape"

const cy = cytoscape({
    container: document.getElementById("cy"),

    elements: [
        { data: { id: "BT1", label: "BT1 (AAA battery holder 12V)" } },
        { data: { id: "R1", label: "R1 (R=1kΩ)" } },
        { data: { id: "e1", source: "BT1", target: "R1", label: "Net-(BT1-+)" } },
        { data: { id: "e2", source: "BT1", target: "R1", label: "Net-(BT1--)" } },
    ],

    style: [
        {
            selector: "node",
            style: {
                "background-color": "#0074D9",
                label: "data(label)",
                color: "#333",
                "text-valign": "bottom",
                "text-margin-y": 5,
            },
        },
        {
            selector: "edge",
            style: {
                width: 2,
                "line-color": "#ccc",
                "target-arrow-color": "#ccc",
                "target-arrow-shape": "triangle",
                "curve-style": "bezier",
            },
        },
    ],

    layout: {
        name: "grid",
    },
})

console.log("Edge count:", cy.edges().length)
