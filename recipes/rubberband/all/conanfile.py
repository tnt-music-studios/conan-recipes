import os

from conan import ConanFile
from conan.tools.files import copy, get
from conan.tools.layout import basic_layout

required_conan_version = ">=2.0"


class RubberBandConan(ConanFile):
    name = "rubberband"
    description = (
        "Audio time-stretching and pitch-shifting library, packaged as sources for its "
        "single-file build"
    )
    license = "GPL-2.0-or-later"
    homepage = "https://breakfastquay.com/rubberband/"
    url = "https://github.com/tnt-music-studios/conan-recipes"
    topics = ("audio", "time-stretching", "pitch-shifting")
    package_type = "header-library"
    no_copy_source = True

    def layout(self):
        basic_layout(self, src_folder="src")

    def package_id(self):
        self.info.clear()

    def source(self):
        get(self, **self.conan_data["sources"][self.version], strip_root=True)

    def package(self):
        copy(
            self,
            "COPYING",
            src=self.source_folder,
            dst=os.path.join(self.package_folder, "licenses"),
        )
        # single/RubberBandSingle.cpp reaches the library through relative ../src includes, and
        # src reaches the public headers through ../rubberband, so the three trees keep their shape.
        for tree in ("rubberband", "single", "src"):
            copy(
                self,
                "*",
                src=os.path.join(self.source_folder, tree),
                dst=os.path.join(self.package_folder, "include", "rubberband", tree),
            )

    def package_info(self):
        self.cpp_info.set_property("cmake_file_name", "rubberband")
        self.cpp_info.set_property("cmake_target_name", "rubberband::rubberband")
        self.cpp_info.bindirs = []
        self.cpp_info.libdirs = []
        self.cpp_info.includedirs = ["include"]
