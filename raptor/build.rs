fn main() {
    // The `cargo test` binary links against `libpython` (an extension module doesn't).
    // `uv`'s Python keeps that library outside the loader's search path,
    // so record its directory in the binary.
    pyo3_build_config::add_libpython_rpath_link_args();
}
