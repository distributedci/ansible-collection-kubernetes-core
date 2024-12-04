Name:           ansible-collection-kubernetes-core
Version:        2.4.2
Release:        1.VERS%{?dist}
Summary:        Kubernetes Collection for Ansible.
License:        GPLv3
URL:            https://galaxy.ansible.com/community/kubernetes
Source0:        ansible-collection-kubernetes-core-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  ansible-packaging
Requires:       python3-jsonpatch
Requires:       python3-kubernetes >= 12.0.0
Requires:       python3-requests-oauthlib

%description
Kubernetes Collection for Ansible (replace community-kubernetes).

%prep
%autosetup -c ansible-collection-kubernetes-core-%{version}-%{release}

%build
rm -f *.tar.gz
ansible-galaxy collection build

%install
install -d -m 0755 %{buildroot}/%{_datadir}/ansible/collections
ansible-galaxy collection install *.tar.gz -p %{buildroot}/%{_datadir}/ansible/collections

%files
%license LICENSE
%doc README.md
%{_datadir}/ansible/collections/ansible_collections/kubernetes/core/

%changelog
* Wed Dec 04 2024 Tony Garcia <tonyg@redhat.com> 2.4.2-1
- New Upstream release

* Mon May 20 2024 Tony Garcia <tonyg@redhat.com> 2.3.2-3
- Add collection requirements
- Move to ansible-packaging to auto-generate ansible dependency

* Mon Aug 29 2022 Frederic Lepied <flepied@redhat.com> 2.3.2-2
- Use ansible-galaxy to build and install

* Mon Jul 04 2022 Pierre Blanc <pblanc@redhat.com> 2.3.2-1
- Initial packaging
