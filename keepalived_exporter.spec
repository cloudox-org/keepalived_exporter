%global debug_package %{nil}
%global user root
%global group root

Name: keepalived_exporter
Version: 0.7.1
Release: 3%{?dist}
Summary: Prometheus exporter for Keepalived metrics
License: ASL 2.0
URL:     https://github.com/gen2brain/keepalived_exporter

Source0: https://github.com/gen2brain/keepalived_exporter/releases/download/v%{version}/%{name}-%{version}-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Export Keepalived service metrics to Prometheus.

%prep
%setup -q -n %{name}-%{version}-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/%{name}
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/%{name}
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.7.1-3
- Sign RPMs with the packages@cloudox.org GPG key (CADB06584F4D48AB)
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.7.1-2
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Normalize changelog headers
* Mon Apr 13 2026 Ivan Garcia <igarcia@cloudox.org> - 0.7.1-1
- Initial packaging for the 0.7.1 branch
