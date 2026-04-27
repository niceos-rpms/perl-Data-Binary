Name:           perl-Data-Binary
Version:        0.01
Release:        1%{?dist}
Summary:        Simple detection of binary versus text in strings
Summary(ru):    Определение «текст/бинарь» для строк

License:        Artistic-2.0
URL:            https://metacpan.org/release/Data-Binary
Source0:        https://cpan.metacpan.org/modules/by-module/Data/Data-Binary-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Encode)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.30
BuildRequires:  perl(Test::More)
BuildRequires:  perl(base)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

%description
This simple module provides string equivalents to the -T / -B operators. Since
those only work on file names and file handles, this module provides the same
functions but on strings. Note that the actual implementation is currently
different because -T / -B are C/XS while this module is pure Perl.

%description -l ru
Data::Binary предоставляет строковые аналоги операторов Perl -T / -B («похоже на
текст» / «похоже на бинарные данные»). В стандартном Perl эти операторы работают
с именами файлов и файловыми дескрипторами, а данный модуль даёт те же проверки
для строк.

Важно: реализация отличается от -T/-B, потому что -T/-B реализованы на уровне
C/XS, а Data::Binary написан на чистом Perl (без XS). Поэтому поведение может
быть не побитово идентичным, но семантика «текст/бинарь» для строк сохраняется.

%prep
%setup -q -n Data-Binary-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%{__rm} -rf %{buildroot}

%{__make} pure_install DESTDIR=%{buildroot}

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%doc changes.txt README readme.txt

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.01-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
