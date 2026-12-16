# Creating Conan packages

Start from a template instead of writing a recipe from memory:

```bash
conan new cmake_lib -d name=hello -d version=1.0
conan create . --build=missing
```

Add `-d requires=zlib/1.3.1` to declare a dependency. There are templates for other build systems, such as `cmake_exe`, `meson_lib`, `autotools_lib`, `msbuild_lib` and `bazel_lib`. For a header-only library, use `header_lib` (Conan 2.17 or later).

## Adapt the generated recipe

- To build sources downloaded from a URL, remove `exports_sources` and list the URL and the SHA-256 of the archive for each version in a `conandata.yml` next to the recipe. Compute the hash with `sha256sum`, or `shasum -a 256` on macOS:

  ```yaml
  sources:
    "1.0":
      url: "https://example.com/hello-1.0.tar.gz"
      sha256: "<sha256 of the archive>"
  ```

  Then add a `source()` method that calls `get(self, **self.conan_data["sources"][self.version], strip_root=True)` from `conan.tools.files`. The same recipe builds every version listed there.
- `package_info()` tells consumers what to link. If CMake consumers expect a specific name, set it with `self.cpp_info.set_property("cmake_file_name", "Hello")` and `self.cpp_info.set_property("cmake_target_name", "Hello::Hello")`.

## Test the package

`conan new` writes a `test_package/` folder, a small project that consumes the package. Its `conanfile.py` requires the package being created with `self.requires(self.tested_reference_str)`, builds an example and runs it in `test()`. Guard the run with `can_run(self)` from `conan.tools.build`, because a cross-built example cannot run on the build machine.

`conan create` runs the test after building. To run it again without rebuilding the package, use `conan test test_package hello/1.0`.

## Upload

Upload only when the user asks, because it publishes the package for other people. Do not write passwords in commands or files. Set the `CONAN_LOGIN_USERNAME` and `CONAN_PASSWORD` environment variables from the CI secrets, and Conan uses them when the server asks for credentials:

```bash
conan remote add myremote <url>
conan upload "hello/*" -r=myremote -c
```

`-c` skips the confirmation that Conan asks for a pattern with `*`.

## Recipes for ConanCenter

Recipes for ConanCenter go to the `conan-io/conan-center-index` repository on GitHub. Read the rules and recipe templates in its `docs/` folder first.
