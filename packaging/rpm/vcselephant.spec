# Rust release builds carry no debuginfo worth packaging.
%global debug_package %{nil}

Name:           vcselephant
Version:        0.9.6
Release:        1%{?dist}
Summary:        Fast native desktop Git client built with Rust and GPUI
License:        Apache-2.0
URL:            https://github.com/hfutnzj/vcselephant
Source0:        %{name}-%{version}.tar.gz
Source1:        %{name}.desktop
Source2:        %{name}.png

# Rust comes from rustup (~/.cargo/bin); Fedora's rust/cargo packages are not
# required, so no BuildRequires for them.
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(vulkan)

Requires:       git-core
Requires:       hicolor-icon-theme
Requires:       vulkan-loader

%description
vcselephant is a fast, native desktop Git client built with Rust and GPUI.
It manages repositories, branches, stashes, worktrees, and commits through
a native Wayland/X11 window.

%prep
%autosetup -n %{name}-%{version}

%build
cd client
# libgit2's TLS stack can fail against GitHub; the git CLI works.
export CARGO_NET_GIT_FETCH_WITH_CLI=true
cargo build --release --locked

%install
install -Dm0755 client/target/release/vcselephant %{buildroot}%{_bindir}/%{name}
install -Dm0644 %{SOURCE1} %{buildroot}%{_datadir}/applications/%{name}.desktop
install -Dm0644 %{SOURCE2} %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/%{name}.png

%files
%license LICENSE NOTICE
%doc README.md CONTRIBUTING.md
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/512x512/apps/%{name}.png

%changelog
* Tue Dec 08 2026 vcselephant maintainers <noreply@users.noreply.github.com> - 0.9.6-1
- Initial Fedora package.
