# Conan 1 to Conan 2

Conan 1 syntax fails in Conan 2. Do not copy Conan 1 code as it is. Translate it with this table.

| Conan 1 | Conan 2 |
|---|---|
| `from conans import ConanFile, CMake, tools` | `from conan import ConanFile` and `from conan.tools.cmake import CMake` |
| `generators = "cmake"`, `cmake_find_package` or `cmake_paths` | `CMakeDeps` and `CMakeToolchain` |
| `include(${CMAKE_BINARY_DIR}/conanbuildinfo.cmake)` and `conan_basic_setup()` | `find_package()` and `target_link_libraries()` with the names that `conan install` prints |
| `CONAN_PKG::zlib` | The target that `conan install` prints, such as `ZLIB::ZLIB` |
| `conan install ..` from the build folder, or `--install-folder` | `conan install .` from the project folder, with `cmake_layout` |
| `conan profile new default --detect` | `conan profile detect --exist-ok` |
| `zlib/1.2.11@` or `zlib/1.2.11@conan/stable` | `zlib/1.2.11` |
| `conan create . user/channel` | `conan create .`, or `conan create . --user=user --channel=channel` to keep them |
| `conan user <user> -r <remote> -p <password>` | `conan remote login <remote> <user> -p <password>`, or the `CONAN_LOGIN_USERNAME` and `CONAN_PASSWORD` environment variables to keep the password out of the command |
| `conan upload <ref> --all -r <remote>` | `conan upload <ref> -r <remote>`. It uploads the binaries by default |
| `[imports]` in `conanfile.txt` or `imports()` in `conanfile.py` | Conan 2 does not run them, and gives no error. To copy the shared libraries of the dependencies, run `conan install . --deployer=runtime_deploy --deployer-folder=bin` |
| `self.deps_cpp_info["zlib"]` | `self.dependencies["zlib"].cpp_info` |
| `build_requires` or `[build_requires]` | `tool_requires` or `[tool_requires]` |
| `self.copy("*.h", dst="include")` | `copy(self, "*.h", self.source_folder, os.path.join(self.package_folder, "include"))` from `conan.tools.files` |
| `tools.get(...)` and `tools.patch(...)` | `get(self, ...)`, `patch(self, ...)` or `apply_conandata_patches(self)` from `conan.tools.files` |
| `del self.settings.compiler.libcxx` in a C library | `languages = "C"` in the recipe. It removes `compiler.libcxx` and `compiler.cppstd` |
| `self.build_requires("cmake/...")` | `self.tool_requires("cmake/...")` in `build_requirements()` |
| `self.cpp_info.names["cmake_find_package"]` | `self.cpp_info.set_property("cmake_file_name", ...)` and `"cmake_target_name"` |
