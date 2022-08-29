Name:           ansible-collection-kubernetes-core
Version:        2.3.2
Release:        2.VERS%{?dist}
Summary:        Kubernetes Collection for Ansible.
License:        UNKNOWN
URL:            https://galaxy.ansible.com/community/kubernetes
Source0:        ansible-collection-kubernetes-core-%{version}.tar.gz
BuildArch:      noarch

Requires:       ansible
BuildRequires:  (ansible >= 2.9.10 or ansible-core >= 2.11.0)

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
* Mon Aug 29 2022 Frederic Lepied <flepied@redhat.com> 2.3.2-2
- Use ansible-galaxy to build and install

* Mon Jul 04 2022 Pierre Blanc <pblanc@redhat.com> 2.3.2-1
- Initial packaging
