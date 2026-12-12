"""AI-based village pond planning backend."""



def _preload_bundled_libraries() -> None:
    """Load shared libraries shipped in ``vendor-libs/`` before GDAL needs them.

    The rasterio wheel links against the system ``libexpat.so.1``, which the
    Vercel function runtime does not provide; ``scripts/vercel_build.sh`` copies
    it there. Elsewhere the directory does not exist and this is a no-op.
    """
    import ctypes
    from pathlib import Path

    for library in sorted((Path(__file__).resolve().parents[1] / "vendor-libs").glob("*.so*")):
        try:
            ctypes.CDLL(str(library), mode=ctypes.RTLD_GLOBAL)
        except OSError:
            pass


_preload_bundled_libraries()
