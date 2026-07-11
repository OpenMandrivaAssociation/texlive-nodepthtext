%global tl_name nodepthtext
%global tl_revision 73069

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1.0
Release:	%{tl_revision}.1
Summary:	Change small texts to remove the depth of the letters
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/nodepthtext
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nodepthtext.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nodepthtext.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Modify small texts in order to remove depth of letters (for small
texts), with automatic raising/scaling.

