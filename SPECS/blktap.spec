%global package_speccommit c08977eaa0c6049d0fb43efefc0c33519070b80e
%global usver 3.55.5
%global xsver 12
%global xsrel %{xsver}%{?xscount}%{?xshash}
%global package_srccommit v3.55.5

%define preview_subrel 0.storagepreview.1

Summary: blktap user space utilities
Name: blktap
Version: 3.55.5
Release: %{?xsrel}.3.%{?preview_subrel}.0.testbuild.2%{?dist}
License: BSD AND GPL-2.0-or-later
Group: System/Hypervisor
URL: https://github.com/xapi-project/blktap
Source0: blktap-3.55.5.tar.gz
Patch0: ca-404370__enable_nbd_client_only_after_completing_handshake.patch
Patch1: cp_54256_log_eopnotsupp
Patch2: ca-408175__distinguish_logging_for_long_nbd_operations.patch
Patch3: CP-308382_fix_sign_conversion_in_coalesce
Patch4: fix_coalesced_size_conversion_in_vhd-util-coalesce.patch
Patch5: ca-416464__return_blkif_rsp_eopnotsupp_for_eopnotsupp.patch
Patch6: prevent_segfault_of_vhd-util_scan_on_vhd_with_corrupt_footer.patch
Patch7: ca-431091__msync_cbt_log_before_munmap.patch
Patch8: ca-429650__validate_guest_blkif_request_segment_bounds.patch
Patch9: ca-429650__bound_nr_segments_by_seg_capacity_and_right-size_buffer-1.patch
Patch10: ca-429650__add_unit_tests_for_blkif_request_segment_validation-1.patch
Patch11: xsa521.patch

BuildRoot: %{_tmppath}/%{name}-%{release}-buildroot
Obsoletes: xen-blktap < 4
BuildRequires: e2fsprogs-devel, libaio-devel, systemd, autoconf, automake, libtool, libuuid-devel
BuildRequires: kernel-headers, xen-libs-devel, zlib-devel, libcmocka-devel, lcov, git
BuildRequires: openssl-devel >= 3.0.9
BuildRequires: devtoolset-11-gcc
BuildRequires: devtoolset-11-binutils
BuildRequires: devtoolset-11-liblsan-devel
BuildRequires: glib2-devel, gnutls-devel, libzstd-devel
%{?_cov_buildrequires}
Requires(post): systemd
Requires(post): /sbin/ldconfig
Requires(preun): systemd
Requires(postun): systemd
Requires(postun): /sbin/ldconfig

Conflicts: sm < 3.0.1

Provides: blktap(nbd) = 2.0

# XCP-ng patches
# git format-patch XS-v3.55.5-12..multi-queue-nbd-ioth-indir-kd-nokick --no-signature --no-numbered --zero-commit
# Required by sm (qcow2). Upstream PR: https://github.com/xapi-project/blktap/pull/417
Patch1001: 0001-Add-an-option-to-use-backup-footer-when-vhd-util-que.patch
Patch1002: 0002-tapdisk-deduplicate-double-assignment-code.patch
Patch1003: 0003-blktap-fix-a-typo-in-libaio-backend.h-header.patch
Patch1004: 0004-tapdisk-document-final-param-in-__tapdisk_xenblkif_r.patch
Patch1005: 0005-tapdisk-use-tapdisk_vbd_for_each_blkif-abstraction.patch
Patch1006: 0006-blkif-Avoid-use-after-free-on-BLKIF_OP_WRITE_BARRIER.patch
Patch1007: 0007-tapdisk-vbd-remove-double-assignment-of-error-variab.patch
Patch1008: 0008-tapdisk-replace-flag-number-by-its-name.patch
Patch1009: 0009-tapdisk-set-generic-TAPDISK_MESSAGE_MAX-limit-inside.patch
Patch1010: 0010-tapdisk-remove-unused-file-tapdisk-diff.c.patch
Patch1011: 0011-blkif-add-a-comment-on-memory-barrier-usage.patch
Patch1012: 0012-tapback-Synchronise-usage-with-code.patch
Patch1013: 0013-tap-ctl-fix-comments-of-tap_ctl_info-function.patch
Patch1014: 0014-tapdisk-fix-hardcoded-array-size-with-a-macro.patch
Patch1015: 0015-tapdisk-Replace-structure-name-in-sizeof.patch
Patch1016: 0016-tapdisk-check-if-RD-macros-are-defined-in-ring.h-sin.patch
Patch1017: 0017-tapdisk-Fix-a-typo-in-util.h-header.patch
Patch1018: 0018-tapdisk-rename-field-pool-to-pool_name.patch
Patch1019: 0019-td-req-remove-unused-field-gref.patch
Patch1020: 0020-td-req-rename-tapreq-as-req.patch
Patch1021: 0021-td-req-remove-old-code.patch
Patch1022: 0022-td-req-fix-typo-in-a-comment.patch
Patch1023: 0023-tapdisk-fix-warnings-about-discard-qualifiers.patch
Patch1024: 0024-Update-definitions-to-use-ANSI-style.patch
Patch1025: 0025-libqcow2-manage-libqcow2-sources-import.patch
Patch1026: 0026-libqcow2-import-vanilla-sources-from-qemu-9.1.1.patch
Patch1027: 0027-libqcow2-build-qcow2-library-for-tapdisk.patch
Patch1028: 0028-libqcow2-fix-support-for-old-components-gcc-glibc-gl.patch
Patch1029: 0029-tapdisk-protect-td_vbd_t-structure.patch
Patch1030: 0030-tapdisk-protect-td_blktap_t-structure.patch
Patch1031: 0031-tapdisk-protect-td_xenblkif-structure.patch
Patch1032: 0032-tapdisk-protect-scheduler-structure.patch
Patch1033: 0033-mocka-fix-scheduler-tests-according-mutex-protection.patch
Patch1034: 0034-tapdisk-protect-td_nbdserver-structures.patch
Patch1035: 0035-libqcow2-prepare-proper-cleanup-of-libqcow2-on-close.patch
Patch1036: 0036-libqcow2-fix-use-after-free-in-qemu_deinit_main_loop.patch
Patch1037: 0037-libqcow2-mask-signals-used-by-tapdisk.patch
Patch1038: 0038-tapdisk-replace-signals-handling-by-signalfd.patch
Patch1039: 0039-qcow2-driver-support-qcow2-images-in-tapdisk.patch
Patch1040: 0040-qcow2-only-check-overlap-which-can-be-done-in-consta.patch
Patch1041: 0041-qcow2-grow-up-caches-size.patch
Patch1042: 0042-tapdisk-vbd-wake-up-scheduler-to-force-check-ring.patch
Patch1043: 0043-tapdisk-blkif-never-lose-a-ring-check-request.patch
Patch1044: 0044-tapdisk-blkif-check-the-ring-every-8-seconds.patch
Patch1045: 0045-libqcow2-fix-use-after-free-of-commit_top_bs-in-comm.patch
Patch1046: 0046-tapdisk-support-new-commit-command.patch
Patch1047: 0047-qcow2-support-commit-command.patch
Patch1048: 0048-tapdisk-support-new-query-command.patch
Patch1049: 0049-qcow2-support-query-command.patch
Patch1050: 0050-tapdisk-support-new-cancel-command.patch
Patch1051: 0051-qcow2-support-cancel-command.patch
Patch1052: 0052-feat-pass-error-details-up-to-tap-ctl-9.patch
Patch1053: 0053-fix-skip-cbtlog-disks-in-commit-related-operations.patch
Patch1054: 0054-qcow2-fix-lost-wakeups-in-the-commit-query-and-cance.patch
Patch1055: 0055-qcow2-Handle-all-job-states-in-cancel.patch
Patch1056: 0056-qcow2-join-thread-and-clean-on-failed-open.patch
Patch1057: 0057-qcow2-fix-use-after-free-of-s-bh-when-a-commit-races.patch
Patch1058: 0058-qcow2-stop-a-commit-job-from-outliving-driver-close.patch
Patch1059: 0059-qcow2-cancel-also-a-created-and-not-yet-running-job.patch
Patch1060: 0060-tapdisk-vbd-fix-image-lookup-when-there-is-no-image.patch
Patch1061: 0061-qcow2-force-thread-naming.patch
Patch1062: 0062-tapdisk-remove-unused-atomicio-source-files.patch
Patch1063: 0063-vhd-check-the-length-at-the-limit-to-throw-ENAMETOOL.patch
Patch1064: 0064-lvm-vhd-use-safe_strncpy-when-needed.patch
Patch1065: 0065-qcow2-fix-qemu-img-lib-dependency.patch
Patch1066: 0066-tapdisk-add-missing-dependencies.patch
Patch1067: 0067-include-prepare-for-multi-queue-support.patch
Patch1068: 0068-include-prepare-for-discard-support.patch
Patch1069: 0069-include-prepare-for-persistent-grant-support.patch
Patch1070: 0070-include-prepare-for-indirect-descriptor-support.patch
Patch1071: 0071-tapdisk-narrow-blkif-locking-to-the-buffer-cache-whe.patch
Patch1072: 0072-tapdisk-nbdserver-Fix-the-handshake-error-path.patch
Patch1073: 0073-tapdisk-nbdserver-unregister-handshake-event-uncondi.patch
Patch1074: 0074-tapdisk-nbdserver-free-nbd-client-on-handshake-error.patch
Patch1075: 0075-tapdisk-nbdserver-remove-useless-handshake-fd.patch
Patch1076: 0076-mockatests-migrate-deprecated-expect_value-to-typed-.patch
Patch1077: 0077-mockatests-migrate-deprecated-check_expected-to-type.patch
Patch1078: 0078-mockatests-migrate-deprecated-assert_in_range-will_r.patch
Patch1079: 0079-mockatests-wrap-both-mknod-and-__xmknod.patch
Patch1080: 0080-tapdisk-wait-for-the-NBD-requests-in-flight-before-c.patch
Patch1081: 0081-tapdisk-nbdserver-reuse-the-data-buffer-of-the-reque.patch
Patch1082: 0082-vhd-replace-atomicio-with-in-tree-io-util-helpers.patch
Patch1083: 0083-blktap-change-MAINTAINERS-to-switch-maintenance-to-V.patch
Patch1084: 0084-tapdisk-replace-list.h-BSD-version-by-GPLv2-from-lin.patch
Patch1085: 0085-aio-rewrite-BSD-code-with-GPLv2-code-from-fio.patch
Patch1086: 0086-build-remove-autogen.sh-file-because-of-GPLv2-licens.patch
Patch1087: 0087-blktap-Change-blktap-license-from-BSD-to-GPLv2.patch
Patch1088: 0088-build-add-C11-compatibility-flag-std-gnu11-in-fact-f.patch
Patch1089: 0089-tapdisk-remove-uneeded-struct-keyword-in-malloc.patch
Patch1090: 0090-tap-ctl-print-commit-progress-with-PRIu64.patch
Patch1091: 0091-tapdisk-remove-request-name.patch
Patch1092: 0092-tap-ctl-use-bool-where-appropriate.patch
Patch1093: 0093-tapdisk-use-bool-where-appropriate.patch
Patch1094: 0094-tapdisk-improve-a-trace.patch
Patch1095: 0095-tapdisk-remove-some-uneeded-include-in-VBD.patch
Patch1096: 0096-qcow2-disable-AVX2-AVX512-optimizations.patch
Patch1097: 0097-tapdisk-improve-errno-handling-on-error-and-signal-p.patch
Patch1098: 0098-tapdisk-document-mutex-lock-ordering-in-VBD.patch
Patch1099: 0099-tap-ctl-fix-memory-leak-in-tap-ct-list.patch
Patch1100: 0100-tapdisk-fix-server-initialization-error-path.patch
Patch1101: 0101-tapdisk-do-not-count-write-barrier-requests.patch
Patch1102: 0102-build-add-a-simple-autogen.sh.patch
Patch1103: 0103-tapdisk-blkif-make-data-structures-and-IPC-multi-que.patch
Patch1104: 0104-tapdisk-xenio-split-context-into-shared-and-per-queu.patch
Patch1105: 0105-tapdisk-server-add-dedicated-IO-threads-with-per-que.patch
Patch1106: 0106-tapdisk-vbd-split-per-queue-state-into-td_vbd_queue_.patch
Patch1107: 0107-tapdisk-handle-TIOCBS-in-IO-threads-WARNING.patch
Patch1108: 0108-tapdisk-support-multi-threading-ie-multi-queue-in-AI.patch
Patch1109: 0109-util-add-__unused-macro.patch
Patch1110: 0110-tapdisk-add-support-for-LTTng-tracepoints.patch
Patch1111: 0111-tapdisk-tracepoints-encode-phase-begin-end-as-ASCII-.patch
Patch1112: 0112-drivers-fix-LTTng-issue-with-fork-and-daemonization.patch
Patch1113: 0113-qcow2-check-if-the-complete-should-notify.patch
Patch1114: 0114-tapdisk-blkif-all-push-the-responses-even-if-not-not.patch
Patch1115: 0115-tapdisk-send-response-before-computing-stats.patch
Patch1116: 0116-tapdisk-vbd-move-some-counters-in-queues.patch
Patch1117: 0117-tapdisk-vbd-consolidate-per-queue-stats.patch
Patch1118: 0118-tapdisk-vbd-reduce-locking-1-4-make-VBD-state-atomic.patch
Patch1119: 0119-tapdisk-vbd-reduce-locking-2-4-drop-vbd-mutex-on-mos.patch
Patch1120: 0120-tapdisk-vbd-reduce-locking-3-4-document-remaining-ho.patch
Patch1121: 0121-tapdisk-vbd-reduce-locking-4-4-make-request-counters.patch
Patch1122: 0122-tapdisk-ctrl-fix-chaotic-indentation.patch
Patch1123: 0123-tapdisk-server-avoid-expected-signals-for-threads.patch
Patch1124: 0124-tapdisk-vbd-fix-pause-and-close-since-multi-threadin.patch
Patch1125: 0125-tapdisk-enable-multi-queue-based-on-driver-capabilit.patch
Patch1126: 0126-tapback-add-options-to-disable-multi-queue.patch
Patch1127: 0127-tapdisk-small-improvements.patch
Patch1128: 0128-tapdisk-vbd-rename-a-callback-and-define-as-static.patch
Patch1129: 0129-scheduler-fix-race-between-mask_event-and-check_fd_e.patch
Patch1130: 0130-tapdisk-move-td_panic-to-utils.patch
Patch1131: 0131-tapdisk-server-properly-terminate-IO-threads.patch
Patch1132: 0132-tapdisk-fix-use-after-free-on-pause-by-draining-back.patch
Patch1133: 0133-qcow2-wake-up-bh-only-when-all-the-iovec-are-queued.patch
Patch1134: 0134-tapdisk-drop-queue-mutex-before-the-eventfd-write-in.patch
Patch1135: 0135-WIP-fix-blkif-destroy-part-1.patch
Patch1136: 0136-WIP-fix-blkif-destroy-part-2.patch
Patch1137: 0137-tapback-fix-long-option-table.patch
Patch1138: 0138-drivers-declare-qcow2-as-multi-queue-capable.patch
Patch1139: 0139-tapdisk-set-default-ASan-options.patch
Patch1140: 0140-drivers-fix-blkif-initialization-order.patch
Patch1141: 0141-drivers-fix-blktap-concurrency-issue.patch
Patch1142: 0142-tapdisk-refactor-to-clarify-function-contract.patch
Patch1143: 0143-tapdisk-don-t-re-arm-req_event-while-polling-in-proc.patch
Patch1144: 0144-drivers-move-queue-events-allocation-from-VDI-openin.patch
Patch1145: 0145-drivers-protect-CBT-log-in-multi-queue.patch
Patch1146: 0146-nbd-split-the-request-type-field-into-flags-and-type.patch
Patch1147: 0147-nbdserver-honour-NBD_CMD_FLAG_REQ_ONE-in-block-statu.patch
Patch1148: 0148-nbdserver-send-a-valid-NBD-error-code-in-simple-repl.patch
Patch1149: 0149-nbdserver-report-errors-on-structured-read-and-block.patch
Patch1150: 0150-block-nbd-avoid-undefined-behavior-when-integer-over.patch
Patch1151: 0151-block-nbd-replace-the-closed-magic-numbers-with-an-e.patch
Patch1152: 0152-block-nbd-flush-and-drain-the-connection-before-send.patch
Patch1153: 0153-block-nbd-remove-uneeded-memcpy-to-display-handle.patch
Patch1154: 0154-block-nbd-mask-the-writer-event-instead-of-re-regist.patch
Patch1155: 0155-nbd-server-small-refactoring.patch
Patch1156: 0156-tapdisk-code-cleanup.patch
Patch1157: 0157-block-nbd-NBD-client-driver-as-multi-queue-capable.patch
Patch1158: 0158-tapdisk-wake-the-main-scheduler-on-remote-changes.patch
Patch1159: 0159-tapdisk-wake-the-queue-thread-on-remote-completions.patch
Patch1160: 0160-drivers-destroy-queue-mutex-at-the-right-place.patch
Patch1161: 0161-tapdisk-compute-the-VBD-driver-flags-from-its-whole-.patch
Patch1162: 0162-block-nbd-give-the-slot-of-a-cancelled-request-back.patch
Patch1163: 0163-block-nbd-report-the-requests-in-flight-with-td_pend.patch
Patch1164: 0164-block-vindex-report-the-requests-in-flight-with-td_p.patch
Patch1165: 0165-tapdisk-wake-the-queue-on-remote-completions-except-.patch
Patch1166: 0166-tapdisk-reduce-MAX_QUEUES-to-2.patch
Patch1167: 0167-COMMENTS-and-FIXME.patch
Patch1168: 0168-qcow2-use-idiomatic-way-to-use-pthread_cond_wait-in-.patch
Patch1169: 0169-Revert-qcow2-use-idiomatic-way-to-use-pthread_cond_w.patch
Patch1170: 0170-qcow2-take-reqs_lock-for-tracked_requests.patch
Patch1171: 0171-qcow2-register-the-QEMU-types-and-block-drivers-once.patch
Patch1172: 0172-qcow2-tail-check-for-new-requests.patch
Patch1173: 0173-qcow2-defer-call-to-batch-aio-requests.patch
Patch1174: 0174-qcow2-enable-iothread.patch
Patch1175: 0175-qcow2-multi-queue-support.patch
Patch1176: 0176-tapdisk-give-pointer-as-parameter-instead-of-copy-st.patch
Patch1177: 0177-qcow2-queue-each-request-to-the-queue-of-its-VBD-que.patch
Patch1178: 0178-tapdisk-vbd-drain-completed_requests-via-a-private-s.patch
Patch1179: 0179-qcow2-run-the-commit-job-requests-in-the-main-AioCon.patch
Patch1180: 0180-qcow2-wake-the-main-loop-of-the-driver-thread-on-clo.patch
Patch1181: 0181-qcow2-count-the-pending-requests-of-each-queue.patch
Patch1182: 0182-tapdisk-support-indirect-requests.patch
Patch1183: 0183-tapback-announce-indirect-segments-to-the-front-ends.patch
Patch1184: 0184-tapdisk-count-the-sectors-of-the-requests-retried-at.patch
Patch1185: 0185-tapdisk-defer-the-ring-kick-while-other-requests-are.patch
Patch1186: 0186-tapdisk-reduce-the-timer-slack-of-the-IO-threads-to-.patch
Patch1187: 0187-tapdisk-avoid-kicking-VBD-from-qcow2-thread.patch
Patch0188: 0188-tapback-pass-the-indirect-segments-option-to-the-sla.patch


%description
Blktap creates kernel block devices which realize I/O requests to
processes implementing virtual hard disk images entirely in user
space.

Typical disk images may be implemented as files, in memory, or
stored on other hosts across the network. The image drivers included
with tapdisk can map disk I/O to sparse file images accessed through
Linux DIO/AIO and VHD images with snapshot functionality.

This packages includes the control utilities needed to create
destroy and manipulate devices ('tap-ctl'), the 'tapdisk' driver
program to perform tap devices I/O, and a number of image drivers.

%package devel
Summary: BlkTap Development Headers and Libraries
Requires: blktap = %{version}
Group: Development/Libraries

%description devel
Blktap and VHD development files.

%prep
%autosetup -p1 -S git
%{?_cov_prepare}

%build
source /opt/rh/devtoolset-11/enable

%{?_cov_make_model:%{_cov_make_model misc/coverity/model.c}}
echo -n %{version} > VERSION
sh autogen.sh
# The following can be used for leak tracing
#%%configure LDFLAGS="$LDFLAGS -lrt -static-liblsan" CFLAGS="$CFLAGS  -Wno-stringop-truncation -fsanitize=leak -ggdb -fno-omit-frame-pointer"
#%%configure CFLAGS="$CFLAGS -Wno-stringop-truncation -Wno-error=analyzer-malloc-leak -Wno-error=analyzer-use-after-free -Wno-error=analyzer-double-free -Wno-error=analyzer-null-dereference -fanalyzer"
%configure
%{?_cov_wrap} make %{?coverage:GCOV=true}

%check
source /opt/rh/devtoolset-11/enable
make clean
make check GCOV=true || (find mockatests -name \*.log -print -exec cat {} \; && false)
#./collect-test-results.sh %{buildroot}/testresults

%install
rm -rf %{buildroot}
make install DESTDIR=%{buildroot}
%{?_cov_install}
mkdir -p %{buildroot}%{_localstatedir}/log/blktap
%if 0%{?coverage:1}
cd ../ && find -name "*.gcno" | grep -v '.libs/' | xargs -d "\n" tar -cvjSf %{buildroot}/%{name}-%{version}.gcno.tar.bz2
%endif
## Remove libtool archive files; they should never be installed
rm -f %{buildroot}%{_libdir}/*.la
## Remove static libraries; they should not be used by other packages
rm -f %{buildroot}%{_libdir}/*.a

%files
%defattr(-,root,root,-)
%docdir /usr/share/doc/%{name}
/usr/share/doc/%{name}
%{_libdir}/*.so.*
%{_bindir}/vhd-util
%{_bindir}/vhd-index
%{_bindir}/tapback
%{_bindir}/cpumond
%{_bindir}/qemu-img
%{_sbindir}/cbt-util
%{_sbindir}/lvm-util
%{_sbindir}/tap-ctl
%{_sbindir}/td-util
%{_sbindir}/td-rated
%{_libexecdir}/tapdisk
%{_sysconfdir}/logrotate.d/blktap
%{_sysconfdir}/cron.daily/prune_tapdisk_logs
%{_sysconfdir}/xensource/bugtool/tapdisk-logs.xml
%{_sysconfdir}/xensource/bugtool/tapdisk-logs/description.xml
%{_localstatedir}/log/blktap
%{_unitdir}/tapback.service
%config(noreplace) %{_sysconfdir}/sysconfig/tapback
%{_unitdir}/cpumond.service

%files devel
%defattr(-,root,root,-)
%doc
%{_libdir}/*.so
%{_includedir}/vhd/*
%{_includedir}/blktap/*
%if 0%{?coverage:1}
/%{name}-%{version}.gcno.tar.bz2
%endif

%post
/sbin/ldconfig
%systemd_post tapback.service
%systemd_post cpumond.service

%preun
%systemd_preun tapback.service
%systemd_preun cpumond.service

%postun
/sbin/ldconfig
%systemd_postun tapback.service
%systemd_postun cpumond.service
if [ $1 -eq 0 ]; then
    rm -f %{_sysconfdir}/udev/rules.d/65-md-incremental.rules
fi

# The posttrans invocation of ldconfig is needed because older
# versions of blktap did not have ldconfig in their postun script.
%posttrans
/sbin/ldconfig

%package -n vhd-util-standalone
Group:   System/Hypervisor
Summary: Standalone vhd-util binary
Conflicts: blktap

%description -n vhd-util-standalone
The package contains a standalone vhd-util binary which can be installed
without requiring other libraries

%files -n vhd-util-standalone
%{_bindir}/vhd-util
%{_libdir}/libvhd.so.*
%{_libdir}/libblockcrypto.so.*

%changelog
* Tue Nov 3 2026 Emmanuel Varagnat <emmanuel.varagnat@vates.tech> - 3.55.5-12.3.0.storagepreview.1
- Multi-queue: up to 2 queues per VBD, each with its own IO thread (AIO, QCOW2, NBD).
- Indirect requests: guest requests larger than 44 KiB, up to 1 MiB (128 KiB by default).
- Performance: less locking, and deferred ring notifications under load.
- NBD: better protocol compliance, error reporting and client reliability.
- Observability: LTTng tracepoints and per-queue statistics.
- Fixes: pause and close races, and CBT logs protected in multi-queue mode.
- Licensing: relicensed from BSD to GPLv2, with maintenance moving to Vates.

* Fri Oct 23 2026 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.55.5-12.3
- Wait for the NBD requests in flight before closing an image

* Fri Oct 16 2026 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.55.5-12.2
- Narrow blkif locking for better performance
- Clean-up unused atomicio files
- Fix GCC stringop-truncation warnings
- Fix tapdisk and libqcow2 dependencies
- Fix NBD server handshake crash
- Fix mockatests on modern mocka library
- Prepare tapdisk to welcome new blkif features

* Wed Oct 14 2026 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.55.5-12.1
- Sync with 3.55.5-12
- Drop patch 0060-Ensure-passed-ring-page-order-is-valid.patch, upstream now
- *** Upstream changelog ***
  * Wed Sep 30 2026 Alex Brett <alex.brett@citrix.com> - 3.55.5-12
  - CA-432084: fix for XSA-521 CVE-2026-102701

* Mon Oct 05 2026 Damien Thenot <damien.thenot@vates.tech> - 3.55.5-11.3
Add patches:
  - 0061-tapdisk-vbd-fix-image-lookup-when-there-is-no-image.patch
  - 0062-qcow2-force-thread-naming.patch

* Mon Oct 05 2026 Damien Thenot <damien.thenot@vates.tech> - 3.55.5-11.2
- Add patch 0060-Ensure-passed-ring-page-order-is-valid.patch

* Fri Sep 11 2026 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.55.5-11.1
- Sync with 3.55.5-10 and 3.55.5-11
- Drop patch 0047-Validate-guest-blkif-request-segment-bounds.patch, upstream now
- Drop patch 0048-Bound-nr_segments-by-seg-capacity-and-right-size-buf.patch, upstream now
- Fix a tapdisk crash trigger by an error on cancel commit job
- Fix a race condition that miss a ring check request
- Grow up qcow2 caches for better performance
- Disable linear overlap checks for better performance
- *** Upstream changelog ***
  * Thu Aug 27 2026 Mark Syms <mark.syms@citrix.com> - 3.55.5-11
  - CA-429650: fixes for XSI-513
  * Wed Aug 26 2026 Mark Syms <mark.syms@citrix.com> - 3.55.5-10
  - CA-431091: msync CBT log mapping before unmapping it

* Wed Aug 26 2026 Damien Thenot <damien.thenot@vates.tech> - 3.55.5-9.5
- Fix a possible out of bound access with blkif sectors
- Use the correct segments limit for blktap requests

* Mon Aug 24 2026 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.55.5-9.4
- Filter cbtlog disk in coalesce commands to avoid ENOTSUPP error and un-coalescable VDIs.

* Fri Jul 03 2026 Mathieu Labourier <mathieu.labourier@vates.tech> - 3.55.5-9.3
- Pass error details up to tap-ctl.
  * The error printed by tap-ctl is now clearer and parsable for tools like SM.
  * Also adds details relative to the tapdisk error that caused the issue (if any).

* Thu Jun 18 2026 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.55.5-9.2
- Avoid concurrent access on vbd requests.
- Fix deadlock on NBD export.
- Fix use-after-free on VDI close.

* Wed May 20 2026 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.55.5-9.1
- Sync with 3.55.5-9
- Drop patch 0002-Prevent-segfault-of-vhd-util-scan-on-VHD-with-corrup.patch, upstream now
- *** Upstream changelog ***
  * Thu Apr 09 2026 Mark Syms <mark.syms@citrix.com> - 3.55.5-9
  - Remove old, obsolete, udev rule override.
  * Wed Jan 28 2026 Mark Syms <mark.syms@citrix.com> - 3.55.5-8
  - Prevent segfault of vhd-util scan on VHD with corrupt footer
  * Thu Aug 28 2025 Mark Syms <mark.syms@cloud.com> - 3.55.5-7
  - CA-416464: return BLKIF_RSP_EOPNOTSUPP for EOPNOTSUPP

* Thu Apr 30 2026 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.55.5-6.7
- Fix tapdisk crash and prevent infinite coalesce

* Fri Apr 24 2026 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.55.5-6.6
- Add GPLv2 to the RPM license list as libqcow2 use this license

* Thu Apr 09 2026 Philippe Coval <philippe.coval@vates.tech> - 3.55.5-6.5
- Fix scriptlet to use udev rule aligned to mdadm

* Tue Apr 07 2026 Damien Thenot <damien.thenot@vates.tech> - 3.55.5-6.4
- Release of QCOW2 support

* Thu Feb 26 2026 Mathieu Labourier <mathieu.labourier@vates.tech> - 3.55.5.6.3
- Prevent segfault of vhd-util scan on VHD with corrupt footer

* Fri Feb 13 2026 Philippe Coval <philippe.coval@vates.tech> - 3.55.5-6.2
- Rebuild with openssl-3

* Mon Sep 08 2025 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.55.5-6.1
- Sync with 3.55.5-6
- Revert openssl 3 dependency from XS specfile (no change compared to previous XCP-ng release)
- Drop patch 0002-CP-308382-fix-sign-conversion-in-coalesce.patch, upstream now
- Drop patch 0003-Fix-coalesced-size-conversion-in-vhd-util-coalesce.patch, upstream now
- *** Upstream changelog ***
  * Thu Jul 31 2025 Mark Syms <mark.syms@cloud.com> - 3.55.5-6
  - Fix coalesced size conversion in vhd-util-coalesce (CP-308382)
  * Mon Jun 23 2025 Mark Syms <mark.syms@cloud.com> - 3.55.5-5
  - Backport fix for CA-408175
  - CP-308382: fix sign conversion in coalesce
  * Mon Apr 07 2025 Mark Syms <mark.syms@cloud.com> - 3.55.5-4
  - CP-54256: log when reporting EOPNOTSUPP
  * Fri Feb 21 2025 Deli Zhang <deli.zhang@cloud.com> - 3.55.5-3
  - CP-50273: Move CCM dependency to OpenSSL 3

* Thu Jul 31 2025 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.55.5-2.3
- Fix a bad integer conversion that interrupts valid coalesce calls on large VDIs
- Add 0002-CP-308382-fix-sign-conversion-in-coalesce.patch
- Add 0003-Fix-coalesced-size-conversion-in-vhd-util-coalesce.patch

* Fri Jul 04 2025 Yann Dirson <yann.dirson@vates.tech> - 3.55.5-2.2
- Drop useless autogen build-dep

* Fri Mar 28 2025 Samuel Verschelde <stormi-xcp@ylix.fr> - 3.55.5-2.1
- Sync with 3.55.5-2
- Drop patch "Add an option to never resolve parent path when vhd-util query is
called" already included in upstream v3.55.5
- *** Upstream changelog ***
  * Tue Feb 11 2025 Mark Syms <mark.syms@cloud.com> - 3.55.5-2
  - CA-404370: enable NBD client only after completing handshake
  * Mon Jan 06 2025 Mark Syms <mark.syms@cloud.com> - 3.55.5-1
  - Add an option to never resolve parent path when vhd-util query is called

* Tue Mar 04 2025 Samuel Verschelde <stormi-xcp@ylix.fr> - 3.55.4-1.1
- Sync with 3.55.4-1
- *** Upstream changelog ***
  * Tue Dec 03 2024 Mark Syms <mark.syms@cloud.com> - 3.55.4-1
  - CA-392151 lcache.c uses wrong buffer size definition
  - CA-403297: when storing read-through do not mirror
  * Mon Nov 18 2024 Mark Syms <mark.syms@cloud.com> - 3.55.3-1
  - CP-52620: enable local caching after opening all other images
  * Tue Nov 05 2024 Tim Smith <tim.smith@cloud.com> - 3.55.2-1
  - CA-387575 Remove static libraries and libtool archives from devel package
  - Correct name of exposed NBD server
  - CA-401174 Filedescriptor leak in NBD option negotiation
  * Mon Sep 16 2024 Tim Smith <tim.smith@cloud.com> - 3.55.1-1
  - Redo the revert of an incorrect NBD FD leak fix
  * Fri Sep 13 2024 Tim Smith <tim.smith@cloud.com> - 3.55.0-1
  - CP-46765 - Fix asan issues in unit tests
  - CA-396659: rationalise bitops and fix overflow issues
  - CA-396659: delete legacy debt utility vhd-update
  - Handle scheduler uuid overflow explictly
  - CP-50952 Autodetect NBD server protocol version on client connect
  - Fix use of incorrect label in error case
  - CA-397082 Properly fix FD leak in NBD server
  - CP-50955 Add a new-style NBD server for each VDI
  * Tue Aug 06 2024 Mark Syms <mark.syms@cloud.com> - 3.54.10-1
  - CA-391882: fix nbd connection fd leak bug
  - Remove some unnecessary build dependencies

* Wed Dec 18 2024 Ronan Abhamon <ronan.abhamon@vates.fr> - 3.54.9-1.2
- Add 0002-Add-an-option-to-use-backup-footer-when-vhd-util-que.patch

* Tue Jun 18 2024 Samuel Verschelde <stormi-xcp@ylix.fr> - 3.54.9-1.1
- Sync with 3.54.9-1
- *** Upstream changelog ***
- * Thu Apr 25 2024 Mark Syms <mark.syms@citrix.com> - 3.54.9-1
- - Address various memory management issues
- * Wed Mar 27 2024 Mark Syms <mark.syms@citrix.com> - 3.54.8-1
- - CP-48048: Blktap fix code coverage (XS8 only)
- - tap-ctl: Improve list output filtering
- - CP-46763: When VBD queue is not ready call the driver completion
- - CP-46778: always issue request via issue_requests
- - CP-46771: separate queue checks for completed and new requests.
- - CP-46764: mask ring event handlers before quiescing the queue
- - CP-46764: When the VBD is quiesced skip checking for requests to submit
- - Fix setting of CFLAGS for mockatests
- - Do not free iconv cd if allocation fails
- - Fix the order of linker options in CBT
- - Fixup various bits of incorrect automake usage
- - CA-384162: Send completions for all partial responses
- - CA-390490: allocate vhd request before locking bat
- - CP-48057: Add unit tests for drivers/scheduler.c

* Mon Apr 08 2024 Samuel Verschelde <stormi-xcp@ylix.fr> - 3.54.6-3.1
- Sync with 3.54.6-3
- *** Upstream changelog ***
- * Fri Jan 26 2024 Mark Syms <mark.syms@citrix.com> - 3.54.6-3
- - Rebuild against libxenstore.so.4

* Mon Jan 22 2024 Samuel Verschelde <stormi-xcp@ylix.fr> - 3.54.6-2.1
- Update to 3.54.6-2
- *** Upstream changelog ***
- * Thu Sep 28 2023 Mark Syms <mark.syms@citrix.com> - 3.54.6-2
- - CP-40871: Enable rate limit control on unpause
- * Thu Sep 07 2023 Mark Syms <mark.syms@citrix.com> - 3.54.6-1
- - CP-40871: return the number of sectors coalesced from vhd-util
- - CP-45025: Avoid retries except in a few specific cases
- - CA-382087: Only write the bitmap if the contents have changed

* Fri Sep 15 2023 Samuel Verschelde <stormi-xcp@ylix.fr> - 3.54.5-1.1
- Update to 3.54.5-1
- *** Upstream changelog ***
- * Tue Aug 01 2023 Mark Syms <mark.syms@citrix.com> - 3.54.5-1
- - Report control timeouts correctly
- * Wed Jun 21 2023 Mark Syms <mark.syms@citrix.com> - 3.54.4-1
- - Remove unused and broken libvhdio
- - CA-377624: Guard against NULL tiocb in lio event handler
- * Wed Apr 12 2023 Mark Syms <mark.syms@citrix.com> - 3.54.3-2
- - Rebuild
- * Wed Mar 29 2023 Mark Syms <mark.syms@citrix.com> - 3.54.3-1
- - Rebuild
- * Mon Feb 27 2023 Mark Syms <mark.syms@citrix.com> - 3.54.2-1
- - Rebuild
- * Fri Feb 17 2023 Mark Syms <mark.syms@citrix.com> - 3.54.1-1
- - Rebuild
- * Thu Feb 16 2023 Mark Syms <mark.syms@citrix.com> - 3.54.0-1
- - Release 3.54.0
- - Update compiler set
- - Various NBD server improvements

* Thu Jul 13 2023 Ronan Abhamon <ronan.abhamon@vates.fr> - 3.53.0-1.1
- Add 0001-Add-an-option-to-never-resolve-parent-path-when-vhd-.patch

* Thu Jan 12 2023 Mark Syms <mark.syms@citrix.com> - 3.53.0-1
- Use NBD in IntelliCache
- Use optimized SMP barriers

* Mon Oct 03 2022 Mark Syms <mark.syms@citrix.com> - 3.52.0-1
- CP-40769: make NBD server listen correctly after open

* Tue Sep 20 2022 Mark Syms <mark.syms@citrix.com> - 3.51.7-1
- Remvoe deprecated support for Nutanix HC storage.

* Wed May 18 2022 Mark Syms <mark.syms@citrix.com> - 3.51.6-1
- CA-366761: fix off by one size calculation in snprintf

* Fri May 13 2022 Mark Syms <mark.syms@citrix.com> - 3.51.5-1
- CA-366761: fix coverity issues

* Tue May 03 2022 Mark Syms <mark.syms@citrix.com> - 3.51.4-1
- CA-366614: prune old blktap logs

* Wed Mar 09 2022 Mark Syms <mark.syms@citrix.com> - 3.51.3-1
- Various bugfixes from OpenXT

* Wed Nov 17 2021 Mark Syms <mark.syms@citrix.com> - 3.51.2-4
- Rebuild

* Mon Aug 23 2021 Mark Syms <mark.syms@citrix.com> - 3.51.2-3
- Revert "CA-356983: move udev rules for td devices to sm"

* Thu Aug 12 2021 Mark Syms <mark.syms@citrix.com> - 3.51.2-2
- CA-356983: move udev rules for td devices to sm

* Thu Jul 15 2021 Mark Syms <mark.syms@citrix.com> - 3.51.2-1
- CA-356180: ensure queue is valid before debug dumping it
- CA-356215: Add more error logs to vhd-util and report on stderr
- CA-356508: handle EINTR in tap-ctl IPC

* Mon Jun 07 2021 Tim Smith <tim.smith@citrix.com> - 3.51.1-1
- CA-353265 Disable posix AIO backend

* Wed Jun 02 2021 Mark Syms <mark.syms@citrix.com> - 3.51.0-1
- CA-355145: guard vbd_stats
- CA-183182: Don't error if there are no tapdisks to signal

* Thu Mar 11 2021 Mark Syms <mark.syms@citrix.com> - 3.50.0-1
- CA-35250 - Fix Coverity issues introduced by CP-32853

* Thu Mar 04 2021 Mark Syms <mark.syms@citrix.com> - 3.49.0-1
- CP-32853 - Add posixaio io backend for read only files.

* Mon Jan 18 2021 Mark Syms <mark.syms@citrix.com> - 3.48.0-1
- CP-35115: implement "New fixed style" nbd option negotiation.

* Mon Jan 04 2021 Mark Syms <mark.syms@citrix.com> - 3.47.0-1
- Update to v3.47.0
- CA-350300: remove duplicated and unchecked call to canonpath

* Fri Dec 11 2020 Mark Syms <mark.syms@citrix.com> - 3.46.0-1
- More coverity fixes

* Fri Dec 04 2020 Mark Syms <mark.syms@citrix.com> - 3.45.0-1
- Various coverity fixes

* Fri Nov 06 2020 Mark Syms <mark.syms@citrix.com> - 3.44.0-1
- CA-347165: validate the VHD header blocksize

* Wed Sep 30 2020 Mark Syms <mark.syms@citrix.com> - 3.43.0-1
- CA-345193: allocate sufficient space in normalize_path
- CA-345193: add unit test to exercise memory allocation error

* Tue Sep 15 2020 Mark Syms <mark.syms@citrix.com> - 3.42.0-1
- CA-343797: (Coverity) fix set of Unintentional integer overflow issues
- CA-343796: (Coverity) exit when insufficient args supplied
- Errno model removal.
- CP-34900: remove command lookup by environment
- feat(vhd/canonpath): add support for DRBD resource path
- feat(libvhd): try to open DRBD devices using the LVM layer
- feat(libvhd): when a DRBD device path is given, do not use LVM layer if device is not up to date
- libvhd: properly check data alignment
- CA-344119: return correct error, snprintf doesn't set errno
- CA-344424: ensure we don't get division by 0

* Tue Sep 01 2020 Mark Syms <mark.syms@citrix.com> - 3.41.0-1
- CP-34221 - Remove unused obsolete MD5
- CP-32988 - In CA-225067 it was discovered cgexec which used to wrap
- CA-343704: Correct the error return for vhd_footer_offset_at_eof
- CP-34867: Reduce use of lseek by storing the current offset in the vhd context

* Tue Jul 21 2020 Mark Syms <mark.syms@citrix.com> - 3.40.0-1
- CA-342553: don't try to read encryption key from raw parent
- CA-342578: fix switch case fall through error

* Mon Jul 13 2020 Mark Syms <mark.syms@citrix.com> - 3.39.0-1
- CP-34313: Fix Coverity Nesting_Indent_Mismatch error
- CP-34313: Coverity: correctly check for non-writeable file
- CP-34313: Coverity: refactor to remove dead code
- CP-34313: Coverity: #if out unused code
- CP-34313: Coverity: remove dead code for ctx_match
- CP-34313: Coverity: call driver td_validate function
- CP-34313: Coverity: remove unreachable code in block_cache_hash
- CP-34313: Coverity: fix STACK_USE errors
- CP-34313: Coverity: ensure nbd id is terminated
- CP-34313: Coverity: use PAGESIZE instead of reading sysconf on each request
- CP-34313: Coverity: use valid printf format string
- CP-34313: Coverity: check that event->fd is valid
- CP-34313: Coverity: close sock in error path
- CP-34313: Coverity: ensure sfd is closed
- CP-34313: Coverity: fix several unused value errors
- Coverity: add model for posix_memalign
- CP-34313: free prv->remote in error path

* Wed Jun 17 2020 Mark Syms <mark.syms@citrix.com> - 3.38.0-1
- CA-340619 - Propagate errors from snaphot creation

* Wed May 20 2020 Mark Syms <mark.syms@citrix.com> - 3.37.0-1
- CA-338603: fix out of band write in tapdisk-control

* Tue Apr 21 2020 Mark Syms <mark.syms@citrix.com> - 3.36.0-1
- CA-338080: prevent segfault if stats have been freed
- CA-338180: Ensure string is terminated
- CA-338180: Correct return type of tapdisk_stats_length
- CA-338176: fix resource leaks in vhd-util copy

* Tue Apr 07 2020 Mark Syms <mark.syms@citrix.com> - 3.35.0-1
- Add some unit tests for tap-ctl
- CA-337493: Fix bug in find minors.

* Wed Mar 25 2020 Mark Syms <mark.syms@citrix.com> - 3.34.0-1
- feat(vhd-util-scan): '-m' supports style brace expressions and pattern list
- fix(vhd-util-scan): compare fnmatch return to FNM_NOMATCH instead of FNM_PATHNAME
- CA-335771: timeouts are deltas not absolute deadlines

* Wed Mar 11 2020 marksy <mark.syms@citrix.com> - 3.33.0-1
- CA-335771: correct missing usage info

* Wed Feb 19 2020 Ming Lu <ming.lu@citrix.com> - 3.32.0-1
- CP-32123: Integrate blktap with CCM openssl 1.1.1

* Tue Dec 10 2019 Mark Syms <mark.syms@citrix.com> - 3.31.0-1
- CP-32675 Use the stable Xen interfaces

* Tue Oct 29 2019 Mark Syms <mark.syms@citrix.com> - 3.30.0-1
- CA-327558: add user-space io_getevents() implementation
- CA-327558: switch to user-space io_getevents
- CA-327558: Do not call fadvise on read cached FD
- Drop libaio-compat.h: libaio.h has everything we need now
- Drop tapdisk-filter.c: dead code
- Drop rwio dead code
- Fix debug mode
- Fix build when TEST is defined
- CA-327558: save and restore entire iocb
- CA-327558: iocb union helper functions
- CA-327558: io merge using pread/pwritev

* Fri Oct 11 2019 Mark Syms <mark.syms@citrix.com> - 3.29.0-1
- Unify definition of LIBBLOCKCRYPTO_NAME
- Add major version to LIBBLOCKCRYPTO_NAME
- CP-30739: enable multi-page rings for tapdisk
- CP-30739: mask the ring events while in polling mode

* Wed Sep 11 2019 Mark Syms <mark.syms@citrix.com> - 3.28.0-1
- CA-326370 Check return code from io_getevents()

* Mon Jun 17 2019 Mark Syms <mark.syms@citrix.com> - 3.27.0-1
- CA-318654: set dependency on xenstored

* Mon Jun 10 2019 Mark Syms <mark.syms@citrix.com> - 3.26.0-1
- CA-320241: remove NBD mirror timeouts, they just add fragility
- CP-27247: Move tapdisk to a blkio cgroup

* Mon May 13 2019 Mark Syms <mark.syms@citrix.com> - 3.25.0-1
- CA-314653: add tracing to nbd failure paths
- CA-314653: log if nbd requests take over 20 seconds to complete

* Tue Apr 16 2019 Mark Syms <mark.syms@citrix.com> - 3.24.0-1
- fix vhd-util keypath validation

* Tue Apr 09 2019 Mark Syms <mark.syms@citrix.com> - 3.23.0-1
- Optimise allocate-and-fill of full blocks

* Wed Mar 06 2019 Mark Syms <mark.syms@citrix.com> - 3.22.0-1
- CA-312256: remove extraneous tracing from libvhd

* Fri Feb 08 2019 Mark Syms <mark.syms@citrix.com> - 3.21.0-1
- Address coverity issue in vhd_cache_load
- CA-307886: add tracing for failure cases
- Fix coverity issues in tests
- CA-310477: fix race in create tap-ctl directory

* Wed Jan 23 2019 Mark Syms <mark.syms@citrix.com> - 3.20.0-1
- CA-306397: amend tracing in physical_device_changed.
- CA-306397: consider empty string read from xs_read to be equiv to NULL

* Tue Jan 08 2019 Mark Syms <mark.syms@citrix.com> - 3.19.0-1
- CA-305951: change xattr_get to tolerate ENOTSUP error

* Mon Dec 17 2018 Mark Syms <mark.syms@citrix.com> - 3.18.0-1
- CA-304648: add guard asserts to prevent overwriting the header
- CA-304653: round up the required number of BAT entries so that the entire data size is accomodated
- CA-304945: Only load crypto library when encryption is used
- CA-304562 Stats use-after-free

* Wed Nov 28 2018 Mark Syms <mark.syms@citrix.com> - 3.17.0-1
- CA-303668: check that both name and new name are passed to vhd-util copy
- CA-303671: initialise variable so that -B functions
- CA-302889: Correct vhd-util copy help strings

* Tue Nov 27 2018 Bob Ball <bob.ball@citrix.com> - 3.16.0-2
- CP-30093: Separate sub-package for vhd-util and dependencies

* Fri Nov 16 2018 Mark Syms <mark.syms@citrix.com> - 3.16.0-1
- CA-299175 Guard against NULL devices
- VHD keyhash support
- VHD encryption support
- remove unused functions
- Only set the image keyhash if we've loaded it
- CP-29602:  remove replication of check for vhd encrpyption
- CP-29690: Update tap-ctl open to take encryption key
- CP-29690: Pass encryption key data down to block-crypto
- CP-29777: VDI.snapshot for encrypted VDIs
- CP-29812: split crypto routines into shared library and dynamically load
- CP-29890: Implement vhd-util copy with optional encryption.

* Mon Oct 15 2018 Mark Syms <mark.syms@citrix.com> - 3.15.0-1
- CP-24320: fix resource leak in vhd-journal.c
- CP-24319: fix resource leak in tapdisk_vbd_add_block_cache
- CP-24321: fix resource leak in vhd_w2u_decode_location
- CP-24323: fix resource leak in vhd_journal_read_batmap_header
- CA-299656: use sizeof(struct sockaddr_in) not the pointer
- Address coverity issues in tapdisk-control.c

* Mon Oct 01 2018 Mark Syms <mark.syms@citrix.com> - 3.14.0-1
- CA-295527: more logging for tap-ctl allocate failures

* Fri Sep 07 2018 Mark Syms <mark.syms@citrix.com> - 3.13.0-1
- CA-295527: Add some more diagnostics so that we know which bit of allocate errors

* Mon Aug 06 2018 Mark Syms <mark.syms@citrix.com> - 3.12.0-1
- CA-227096 Allow stashed passed fds to overwrite with the same name

* Wed Jul 25 2018 Mark Syms <mark.syms@citrix.com> - 3.11.0-1
- CA-294079 Revert "CA-205513: Removing bad fds from the fdset passed to select call."

* Thu Jul 19 2018 Tim Smith <tim.smith@citrix.com> - 3.10.0-2.0
- Add ldconfig in posttrans to support update from older versions

* Mon Jul 16 2018 Mark Syms <mark.syms@citrix.com> - 3.10.0-1
- valve: fix duplicated forwarding

* Wed Jul 11 2018 Mark Syms <mark.syms@citrix.com> - 3.9.0-1
- XOP-944 Fix crashes and errors in stats
- CP-24318: Closed resource leak in vhd_macx_decode_location()
- CA-293563 prevent race when creating blktap/control device node
- Update coverage profile dirs so that product and test code match
- make O_DIRECT optional

* Thu Jun 28 2018 Tim Smith <tim.smith@citrix.com> - 3.8.0-2.0
- Run ldconfig on install/uninstall

* Mon Jun 18 2018 Mark Syms <mark.syms@citrix.com> - 3.8.0-1
- Update specfile template
- Remove VERSION and WHATS_NEW files, this information is in git history and tags
- Remove WHATS_NEW from Makefile.am

* Fri May 25 2018 marksy <mark.syms@citrix.com> - 3.7.0-1.0
- CA-285194: ensure that tapdisk logs if it exits and also on opening its control

* Fri May 25 2018 marksy <mark.syms@citrix.com> - 3.6.0-1.0
- Release 3.6.0

* Tue Apr 10 2018 marksy <mark.syms@citrix.com> - 3.5.0-1.17
- CA-277128: remove redundant, broken RRD code from tapdisk

* Tue Mar 27 2018 marksy <mark.syms@citrix.com> - 3.5.0-1.16
- Gather the gcov coverage files during build

* Fri Feb 16 2018 marksy <mark.syms@citrix.com> - 3.5.0-1.15
- CP-26852: Support building with upstream Linux

* Tue Jan 30 2018 marksy <mark.syms@citrix.com> - 3.5.0-1.14
- Convert patch to use tabs for merge to github
- Reorder patchqueue with patches commited to github
- CA-220042: Add missing half of pull request 191 to patchqueue
- Update patchqueue patch to match the github pull request

* Wed Dec 06 2017 marksy <mark.syms@citrix.com> - 3.5.0-1.13
- CP-20541 Enable conditional coverage build

* Thu Oct 12 2017 marksy <mark.syms@citrix.com> - 3.5.0-1.12
- Patch cleanup

* Wed Oct 11 2017 marksy <mark.syms@citrix.com> - 3.5.0-1.11
- CA-268288: Send logpath as an additional write

* Wed Sep 27 2017 marksy <mark.syms@citrix.com> - 3.5.0-xs.1+1.10
- CP-23545: Extend tap-ctl create to consider CBT parameters
- CP-23920: [Unit test] Increase test coverage for cbt-util coalesce
- CP-24547: [Unit test] Increase test coverage for cbt-util set
