#!/bin/sh
# https://staff.washington.edu/shrike/unix/linux/configuring-a-basic-network-router-in-intird/
set -e
PREREQ=""
prereqs()
{
    echo "${PREREQ}"
}
case "${1}" in
    prereqs)
        prereqs
        exit 0
        ;;
esac

. /usr/share/initramfs-tools/hook-functions

manual_add_modules nf_tables libcrc32 nfnetlink nft_chain_nat nft_nat nft_masq nft_conntrack nft_defrag_ipv4 nft_defrag_ipv6
copy_exec /usr/sbin/nft
copy_file config /etc/initramfs-tools/nftables.conf /etc/nftables.conf