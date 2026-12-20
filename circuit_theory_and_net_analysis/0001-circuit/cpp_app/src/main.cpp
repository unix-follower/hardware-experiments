#include "circuit1_analysis.hpp"
#include <boost/stacktrace.hpp>
#include <cxxopts.hpp>
#include <filesystem>
#include <iostream>
#include <stdexcept>
#include <string>

namespace {
/**
 * Similar to Java style
 */
void printTrace(const std::string &exception_msg = "An error occurred") {
  boost::stacktrace::stacktrace stacktrace;

  // Java prints the Exception message on the first line
  std::cerr << exception_msg << '\n';

  for (const auto &frame : stacktrace) {
    // Skip printing the tracing utility function itself
    if (frame.name().contains("printTrace")) {
      continue;
    }

    // Extract just the file name out of the absolute file path
    std::string file_name =
        std::filesystem::path(frame.source_file()).filename().string();
    if (file_name.empty()) {
      file_name = "Unknown Source";
    }

    // Format exactly like Java: "\tat method(file:line)"
    std::cerr << "\tat " << frame.name() << "(" << file_name;
    if (frame.source_line() > 0) {
      std::cerr << ":" << frame.source_line();
    }
    std::cerr << ")\n";
  }
}
} // namespace

int main(int argc, char *argv[]) {
  try {
    cxxopts::Options options("Circuit 1 analysis", "Usage");
    options.add_options()("h,help", "Print usage");

    try {
      const auto result = options.parse(argc, argv);

      if (result.count("help")) {
        std::cout << options.help() << '\n';
        return 0;
      }
      app::analyzeGraph();
      return 0;
    } catch (const cxxopts::exceptions::parsing &e) {
      std::cerr << "Error parsing options: " << e.what() << '\n';
      std::cerr << options.help() << '\n';
      return EXIT_FAILURE;
    } catch (const std::exception &e) {
      printTrace(e.what());
      return -1;
    }
  } catch (...) {
    printTrace("Unknown error");
    return -2;
  }
}
