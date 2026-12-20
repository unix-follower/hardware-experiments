find_package(Boost REQUIRED COMPONENTS stacktrace_backtrace graph)

add_library(circuit1_analysis
    circuit1_analysis.hpp
    circuit1_analysis.cpp
)
add_executable(circuit1_analysis_app main.cpp)
set_target_properties(circuit1_analysis_app PROPERTIES OUTPUT_NAME circuit1_analysis_app)
target_compile_definitions(circuit1_analysis PUBLIC BOOST_STACKTRACE_USE_BACKTRACE)
target_link_libraries(circuit1_analysis PUBLIC Boost::graph Boost::stacktrace_backtrace dl)
target_link_libraries(circuit1_analysis_app PUBLIC circuit1_analysis)
