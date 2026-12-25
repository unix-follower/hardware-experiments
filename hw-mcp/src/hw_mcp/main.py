from mcp.server import MCPServer

mcp = MCPServer("hw-mcp")


@mcp.tool()
def ohms_law(current: float, resistance: float) -> float:
    """Ohm's law: V = I * R."""
    return current * resistance


@mcp.resource(
    "resource://ohms-law-resources",
    name="ohms-law-resources",
    mime_type="application/json",
)
def get_ohms_law_resources():
    """Ohm's law resources."""
    return [
        "https://www.omnicalculator.com/physics/ohms-law",
        "https://www.inchcalculator.com/ohms-law-calculator/",
    ]


def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
