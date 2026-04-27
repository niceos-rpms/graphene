Name:           graphene
Version:        1.10.8
Release:        1%{?dist}
Summary:        Graphics math and geometry library
Summary(ru):    Библиотека математики и геометрии для графики

License:        MIT
URL:            https://github.com/ebassi/graphene
Source0:        https://download.gnome.org/sources/graphene/1.10/graphene-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  gobject-introspection-devel
BuildRequires:  meson >= 0.50.1
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(gobject-2.0) >= 2.30.0

# RU: Для сборки introspection/typelib и installed-tests (используется gst-plugins-base).
# EN: For introspection/typelib and installed-tests build (used by gst-plugins-base).
#BuildRequires: gtk-doc

%description
Graphene is a thin layer of types and functions needed to write graphics code.
It provides vector and matrix types and related operations optimized for
performance.

%description -l ru
Graphene — библиотека типов и функций, необходимых для разработки графического
кода. Она предоставляет векторы, матрицы и операции над ними, оптимизированные
для производительности.

%package        devel
Summary:        Development files for Graphene
Summary(ru):    Файлы разработки для Graphene
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Development headers, pkg-config files and symlinks for Graphene.

%description -l ru -n %{name}-devel
Заголовочные файлы, pkg-config и линковочные симлинки для разработки с Graphene.

%prep
%autosetup -p1

%build
%meson \
    -Dgtk_doc=false \
%ifarch %{arm}
    -Darm_neon=false \
%endif
    -Dinstalled_tests=true
%meson_build

%install
%meson_install

find %{buildroot} -type f -name '*.la' -delete

%check
%meson_test

%files
%license LICENSE.txt
%doc README.md
%{_libdir}/libgraphene-1.0.so.0*
%{_libdir}/girepository-1.0/Graphene-1.0.typelib

%files -n %{name}-devel
%{_libdir}/graphene-1.0/include/graphene-config.h
%{_includedir}/graphene-1.0/
%{_libdir}/libgraphene-1.0.so
%{_libdir}/pkgconfig/graphene-1.0.pc
%{_libdir}/pkgconfig/graphene-gobject-1.0.pc
%{_datadir}/gir-1.0/Graphene-1.0.gir
%{_libexecdir}/installed-tests/graphene-1.0/*
%{_datadir}/installed-tests/graphene-1.0/*

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 1.10.8-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
