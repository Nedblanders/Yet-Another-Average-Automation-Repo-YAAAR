# SNMP MIB module (IPMCAST-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IPMCAST-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:32:30 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(IANAipMRouteProtocol,
 IANAipRouteProtocol) = mibBuilder.importSymbols(
    "IANA-RTPROTO-MIB",
    "IANAipMRouteProtocol",
    "IANAipRouteProtocol")

(InterfaceIndex,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType,
 InetVersion,
 InetZoneIndex) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType",
    "InetVersion",
    "InetZoneIndex")

(LangTag,) = mibBuilder.importSymbols(
    "LANGTAG-TC-MIB",
    "LangTag")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso,
 mib_2) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso",
    "mib-2")

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ipMcastMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 168)
)
if mibBuilder.loadTexts:
    ipMcastMIB.setRevisions(
        ("2007-11-09 00:00",)
    )
if mibBuilder.loadTexts:
    ipMcastMIB.setLastUpdated("200711090000Z")
if mibBuilder.loadTexts:
    ipMcastMIB.setOrganization("IETF MBONE Deployment (MBONED) Working Group")
if mibBuilder.loadTexts:
    ipMcastMIB.setContactInfo("David McWalter Data Connection Limited 100 Church Street Enfield, EN2 6BQ UK Phone: +44 208 366 1177 EMail: dmcw@dataconnection.com Dave Thaler Microsoft Corporation One Microsoft Way Redmond, WA 98052-6399 US Phone: +1 425 703 8835 EMail: dthaler@dthaler.microsoft.com Andrew Kessler Cisco Systems 425 E. Tasman Drive San Jose, CA 95134 US Phone: +1 408 526 5139 EMail: kessler@cisco.com")
if mibBuilder.loadTexts:
    ipMcastMIB.setDescription("The MIB module for management of IP Multicast, including multicast routing, data forwarding, and data reception. Copyright (C) The IETF Trust (2007). This version of this MIB module is part of RFC 5132; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_IpMcast_ObjectIdentity = ObjectIdentity
ipMcast = _IpMcast_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 168, 1)
)
_IpMcastEnabled_Type = TruthValue
_IpMcastEnabled_Object = MibScalar
ipMcastEnabled = _IpMcastEnabled_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 1),
    _IpMcastEnabled_Type()
)
ipMcastEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ipMcastEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastEnabled.setDescription("The enabled status of IP Multicast function on this system. The storage type of this object is determined by ipMcastDeviceConfigStorageType.")
_IpMcastRouteEntryCount_Type = Gauge32
_IpMcastRouteEntryCount_Object = MibScalar
ipMcastRouteEntryCount = _IpMcastRouteEntryCount_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 2),
    _IpMcastRouteEntryCount_Type()
)
ipMcastRouteEntryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteEntryCount.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteEntryCount.setDescription("The number of rows in the ipMcastRouteTable. This can be used to check for multicast routing activity, and to monitor the multicast routing table size.")
_IpMcastInterfaceTable_Object = MibTable
ipMcastInterfaceTable = _IpMcastInterfaceTable_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 3)
)
if mibBuilder.loadTexts:
    ipMcastInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastInterfaceTable.setDescription("The (conceptual) table used to manage the multicast protocol active on an interface.")
_IpMcastInterfaceEntry_Object = MibTableRow
ipMcastInterfaceEntry = _IpMcastInterfaceEntry_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 3, 1)
)
ipMcastInterfaceEntry.setIndexNames(
    (0, "IPMCAST-MIB", "ipMcastInterfaceIPVersion"),
    (0, "IPMCAST-MIB", "ipMcastInterfaceIfIndex"),
)
if mibBuilder.loadTexts:
    ipMcastInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastInterfaceEntry.setReference("RFC 4293 ipIfStatsTable")
if mibBuilder.loadTexts:
    ipMcastInterfaceEntry.setDescription("An entry (conceptual row) containing the multicast protocol information for a particular interface. Per-interface multicast forwarding statistics are also available in ipIfStatsTable.")
_IpMcastInterfaceIPVersion_Type = InetVersion
_IpMcastInterfaceIPVersion_Object = MibTableColumn
ipMcastInterfaceIPVersion = _IpMcastInterfaceIPVersion_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 3, 1, 1),
    _IpMcastInterfaceIPVersion_Type()
)
ipMcastInterfaceIPVersion.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastInterfaceIPVersion.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastInterfaceIPVersion.setDescription("The IP version of this row.")
_IpMcastInterfaceIfIndex_Type = InterfaceIndex
_IpMcastInterfaceIfIndex_Object = MibTableColumn
ipMcastInterfaceIfIndex = _IpMcastInterfaceIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 3, 1, 2),
    _IpMcastInterfaceIfIndex_Type()
)
ipMcastInterfaceIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastInterfaceIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastInterfaceIfIndex.setDescription("The index value that uniquely identifies the interface to which this entry is applicable. The interface identified by a particular value of this index is the same interface as identified by the same value of the IF-MIB's ifIndex.")


class _IpMcastInterfaceTtl_Type(Unsigned32):
    """Custom type ipMcastInterfaceTtl based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_IpMcastInterfaceTtl_Type.__name__ = "Unsigned32"
_IpMcastInterfaceTtl_Object = MibTableColumn
ipMcastInterfaceTtl = _IpMcastInterfaceTtl_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 3, 1, 3),
    _IpMcastInterfaceTtl_Type()
)
ipMcastInterfaceTtl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ipMcastInterfaceTtl.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastInterfaceTtl.setDescription("The datagram Time to Live (TTL) threshold for the interface. Any IP multicast datagrams with a TTL (IPv4) or Hop Limit (IPv6) less than this threshold will not be forwarded out the interface. The default value of 0 means all multicast packets are forwarded out the interface. A value of 256 means that no multicast packets are forwarded out the interface.")


class _IpMcastInterfaceRateLimit_Type(Unsigned32):
    """Custom type ipMcastInterfaceRateLimit based on Unsigned32"""
    defaultValue = 0


_IpMcastInterfaceRateLimit_Type.__name__ = "Unsigned32"
_IpMcastInterfaceRateLimit_Object = MibTableColumn
ipMcastInterfaceRateLimit = _IpMcastInterfaceRateLimit_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 3, 1, 4),
    _IpMcastInterfaceRateLimit_Type()
)
ipMcastInterfaceRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ipMcastInterfaceRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastInterfaceRateLimit.setDescription("The rate-limit, in kilobits per second, of forwarded multicast traffic on the interface. A rate-limit of 0 indicates that no rate limiting is done.")


class _IpMcastInterfaceStorageType_Type(StorageType):
    """Custom type ipMcastInterfaceStorageType based on StorageType"""
    defaultValue = 3


_IpMcastInterfaceStorageType_Type.__name__ = "StorageType"
_IpMcastInterfaceStorageType_Object = MibTableColumn
ipMcastInterfaceStorageType = _IpMcastInterfaceStorageType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 3, 1, 5),
    _IpMcastInterfaceStorageType_Type()
)
ipMcastInterfaceStorageType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ipMcastInterfaceStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastInterfaceStorageType.setDescription("The storage type for this row. Rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_IpMcastSsmRangeTable_Object = MibTable
ipMcastSsmRangeTable = _IpMcastSsmRangeTable_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 4)
)
if mibBuilder.loadTexts:
    ipMcastSsmRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastSsmRangeTable.setReference("RFC 3569")
if mibBuilder.loadTexts:
    ipMcastSsmRangeTable.setDescription("This table is used to create and manage the range(s) of group addresses to which SSM semantics should be applied.")
_IpMcastSsmRangeEntry_Object = MibTableRow
ipMcastSsmRangeEntry = _IpMcastSsmRangeEntry_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 4, 1)
)
ipMcastSsmRangeEntry.setIndexNames(
    (0, "IPMCAST-MIB", "ipMcastSsmRangeAddressType"),
    (0, "IPMCAST-MIB", "ipMcastSsmRangeAddress"),
    (0, "IPMCAST-MIB", "ipMcastSsmRangePrefixLength"),
)
if mibBuilder.loadTexts:
    ipMcastSsmRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastSsmRangeEntry.setReference("RFC 3569")
if mibBuilder.loadTexts:
    ipMcastSsmRangeEntry.setDescription("An entry (conceptual row) containing a range of group addresses to which SSM semantics should be applied. Object Identifiers (OIDs) are limited to 128 sub-identifiers, but this limit is not enforced by the syntax of this entry. In practice, this does not present a problem, because IP address types allowed by conformance statements do not exceed this limit.")
_IpMcastSsmRangeAddressType_Type = InetAddressType
_IpMcastSsmRangeAddressType_Object = MibTableColumn
ipMcastSsmRangeAddressType = _IpMcastSsmRangeAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 4, 1, 1),
    _IpMcastSsmRangeAddressType_Type()
)
ipMcastSsmRangeAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastSsmRangeAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastSsmRangeAddressType.setDescription("The address type of the multicast group prefix.")
_IpMcastSsmRangeAddress_Type = InetAddress
_IpMcastSsmRangeAddress_Object = MibTableColumn
ipMcastSsmRangeAddress = _IpMcastSsmRangeAddress_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 4, 1, 2),
    _IpMcastSsmRangeAddress_Type()
)
ipMcastSsmRangeAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastSsmRangeAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastSsmRangeAddress.setReference("RFC 2365, RFC 4291 Section 2.7, RFC 3306 Sections 4, 6, and 7")
if mibBuilder.loadTexts:
    ipMcastSsmRangeAddress.setDescription("The multicast group address which, when combined with ipMcastSsmRangePrefixLength, gives the group prefix for this SSM range. The InetAddressType is given by ipMcastSsmRangeAddressType. This address object is only significant up to ipMcastSsmRangePrefixLength bits. The remaining address bits are set to zero. This is especially important for this index field, which is part of the index of this entry. Any non-zero bits would signify an entirely different entry. For IPv6 SSM address ranges, only ranges prefixed by FF3x::/16 are permitted, where 'x' is a valid IPv6 RFC 4291 multicast address scope. The syntax of the address range is given by RFC 3306, Sections 4 and 7. For addresses of type ipv4z or ipv6z, the appended zone index is significant even though it lies beyond the prefix length. The use of these address types indicate that this SSM range entry applies only within the given zone. Zone index zero is not valid in this table. If non-global scope SSM range entries are present, then consistent ipMcastBoundaryTable entries are required on routers at the zone boundary.")
_IpMcastSsmRangePrefixLength_Type = InetAddressPrefixLength
_IpMcastSsmRangePrefixLength_Object = MibTableColumn
ipMcastSsmRangePrefixLength = _IpMcastSsmRangePrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 4, 1, 3),
    _IpMcastSsmRangePrefixLength_Type()
)
ipMcastSsmRangePrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastSsmRangePrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastSsmRangePrefixLength.setReference("RFC 2365, RFC 4291 Section 2.7, RFC 3306 Sections 4, 6, and 7")
if mibBuilder.loadTexts:
    ipMcastSsmRangePrefixLength.setDescription("The length in bits of the mask which, when combined with ipMcastSsmRangeAddress, gives the group prefix for this SSM range. The InetAddressType is given by ipMcastSsmRangeAddressType. For values 'ipv4' and 'ipv4z', this object must be in the range 4..32. For values 'ipv6' and 'ipv6z', this object must be in the range 8..128.")
_IpMcastSsmRangeRowStatus_Type = RowStatus
_IpMcastSsmRangeRowStatus_Object = MibTableColumn
ipMcastSsmRangeRowStatus = _IpMcastSsmRangeRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 4, 1, 4),
    _IpMcastSsmRangeRowStatus_Type()
)
ipMcastSsmRangeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMcastSsmRangeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastSsmRangeRowStatus.setDescription("The status of this row, by which rows in this table can be created and destroyed. This status object can be set to active(1) without setting any other columnar objects in this entry. All writeable objects in this entry can be modified when the status of this entry is active(1).")


class _IpMcastSsmRangeStorageType_Type(StorageType):
    """Custom type ipMcastSsmRangeStorageType based on StorageType"""
    defaultValue = 3


_IpMcastSsmRangeStorageType_Type.__name__ = "StorageType"
_IpMcastSsmRangeStorageType_Object = MibTableColumn
ipMcastSsmRangeStorageType = _IpMcastSsmRangeStorageType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 4, 1, 5),
    _IpMcastSsmRangeStorageType_Type()
)
ipMcastSsmRangeStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMcastSsmRangeStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastSsmRangeStorageType.setDescription("The storage type for this row. Rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_IpMcastRouteTable_Object = MibTable
ipMcastRouteTable = _IpMcastRouteTable_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5)
)
if mibBuilder.loadTexts:
    ipMcastRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteTable.setDescription("The (conceptual) table containing multicast routing information for IP datagrams sent by particular sources to the IP multicast groups known to this router.")
_IpMcastRouteEntry_Object = MibTableRow
ipMcastRouteEntry = _IpMcastRouteEntry_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1)
)
ipMcastRouteEntry.setIndexNames(
    (0, "IPMCAST-MIB", "ipMcastRouteGroupAddressType"),
    (0, "IPMCAST-MIB", "ipMcastRouteGroup"),
    (0, "IPMCAST-MIB", "ipMcastRouteGroupPrefixLength"),
    (0, "IPMCAST-MIB", "ipMcastRouteSourceAddressType"),
    (0, "IPMCAST-MIB", "ipMcastRouteSource"),
    (0, "IPMCAST-MIB", "ipMcastRouteSourcePrefixLength"),
)
if mibBuilder.loadTexts:
    ipMcastRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteEntry.setDescription("An entry (conceptual row) containing the multicast routing information for IP datagrams from a particular source and addressed to a particular IP multicast group address. OIDs are limited to 128 sub-identifiers, but this limit is not enforced by the syntax of this entry. In practice, this does not present a problem, because IP address types allowed by conformance statements do not exceed this limit.")
_IpMcastRouteGroupAddressType_Type = InetAddressType
_IpMcastRouteGroupAddressType_Object = MibTableColumn
ipMcastRouteGroupAddressType = _IpMcastRouteGroupAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 1),
    _IpMcastRouteGroupAddressType_Type()
)
ipMcastRouteGroupAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteGroupAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteGroupAddressType.setDescription("A value indicating the address family of the address contained in ipMcastRouteGroup. Legal values correspond to the subset of address families for which multicast forwarding is supported.")
_IpMcastRouteGroup_Type = InetAddress
_IpMcastRouteGroup_Object = MibTableColumn
ipMcastRouteGroup = _IpMcastRouteGroup_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 2),
    _IpMcastRouteGroup_Type()
)
ipMcastRouteGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteGroup.setDescription("The IP multicast group address which, when combined with the corresponding value specified in ipMcastRouteGroupPrefixLength, identifies the groups for which this entry contains multicast routing information. This address object is only significant up to ipMcastRouteGroupPrefixLength bits. The remaining address bits are set to zero. This is especially important for this index field, which is part of the index of this entry. Any non-zero bits would signify an entirely different entry. For addresses of type ipv4z or ipv6z, the appended zone index is significant even though it lies beyond the prefix length. The use of these address types indicate that this forwarding state applies only within the given zone. Zone index zero is not valid in this table.")
_IpMcastRouteGroupPrefixLength_Type = InetAddressPrefixLength
_IpMcastRouteGroupPrefixLength_Object = MibTableColumn
ipMcastRouteGroupPrefixLength = _IpMcastRouteGroupPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 3),
    _IpMcastRouteGroupPrefixLength_Type()
)
ipMcastRouteGroupPrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteGroupPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteGroupPrefixLength.setDescription("The length in bits of the mask which, when combined with the corresponding value of ipMcastRouteGroup, identifies the groups for which this entry contains multicast routing information. The InetAddressType is given by ipMcastRouteGroupAddressType. For values 'ipv4' and 'ipv4z', this object must be in the range 4..32. For values 'ipv6' and 'ipv6z', this object must be in the range 8..128.")
_IpMcastRouteSourceAddressType_Type = InetAddressType
_IpMcastRouteSourceAddressType_Object = MibTableColumn
ipMcastRouteSourceAddressType = _IpMcastRouteSourceAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 4),
    _IpMcastRouteSourceAddressType_Type()
)
ipMcastRouteSourceAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteSourceAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteSourceAddressType.setDescription("A value indicating the address family of the address contained in ipMcastRouteSource. A value of unknown(0) indicates a non-source-specific entry, corresponding to all sources in the group. Otherwise, the value MUST be the same as the value of ipMcastRouteGroupType.")
_IpMcastRouteSource_Type = InetAddress
_IpMcastRouteSource_Object = MibTableColumn
ipMcastRouteSource = _IpMcastRouteSource_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 5),
    _IpMcastRouteSource_Type()
)
ipMcastRouteSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteSource.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteSource.setDescription("The network address which, when combined with the corresponding value of ipMcastRouteSourcePrefixLength, identifies the sources for which this entry contains multicast routing information. This address object is only significant up to ipMcastRouteSourcePrefixLength bits. The remaining address bits are set to zero. This is especially important for this index field, which is part of the index of this entry. Any non-zero bits would signify an entirely different entry. For addresses of type ipv4z or ipv6z, the appended zone index is significant even though it lies beyond the prefix length. The use of these address types indicate that this source address applies only within the given zone. Zone index zero is not valid in this table.")
_IpMcastRouteSourcePrefixLength_Type = InetAddressPrefixLength
_IpMcastRouteSourcePrefixLength_Object = MibTableColumn
ipMcastRouteSourcePrefixLength = _IpMcastRouteSourcePrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 6),
    _IpMcastRouteSourcePrefixLength_Type()
)
ipMcastRouteSourcePrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteSourcePrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteSourcePrefixLength.setDescription("The length in bits of the mask which, when combined with the corresponding value of ipMcastRouteSource, identifies the sources for which this entry contains multicast routing information. The InetAddressType is given by ipMcastRouteSourceAddressType. For the value 'unknown', this object must be zero. For values 'ipv4' and 'ipv4z', this object must be in the range 4..32. For values 'ipv6' and 'ipv6z', this object must be in the range 8..128.")
_IpMcastRouteUpstreamNeighborType_Type = InetAddressType
_IpMcastRouteUpstreamNeighborType_Object = MibTableColumn
ipMcastRouteUpstreamNeighborType = _IpMcastRouteUpstreamNeighborType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 7),
    _IpMcastRouteUpstreamNeighborType_Type()
)
ipMcastRouteUpstreamNeighborType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteUpstreamNeighborType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteUpstreamNeighborType.setReference("RFC 5015")
if mibBuilder.loadTexts:
    ipMcastRouteUpstreamNeighborType.setDescription("A value indicating the address family of the address contained in ipMcastRouteUpstreamNeighbor. An address type of unknown(0) indicates that the upstream neighbor is unknown, for example in BIDIR-PIM.")
_IpMcastRouteUpstreamNeighbor_Type = InetAddress
_IpMcastRouteUpstreamNeighbor_Object = MibTableColumn
ipMcastRouteUpstreamNeighbor = _IpMcastRouteUpstreamNeighbor_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 8),
    _IpMcastRouteUpstreamNeighbor_Type()
)
ipMcastRouteUpstreamNeighbor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteUpstreamNeighbor.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteUpstreamNeighbor.setDescription("The address of the upstream neighbor (for example, RPF neighbor) from which IP datagrams from these sources to this multicast address are received.")
_IpMcastRouteInIfIndex_Type = InterfaceIndexOrZero
_IpMcastRouteInIfIndex_Object = MibTableColumn
ipMcastRouteInIfIndex = _IpMcastRouteInIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 9),
    _IpMcastRouteInIfIndex_Type()
)
ipMcastRouteInIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteInIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteInIfIndex.setReference("RFC 5015")
if mibBuilder.loadTexts:
    ipMcastRouteInIfIndex.setDescription("The value of ifIndex for the interface on which IP datagrams sent by these sources to this multicast address are received. A value of 0 indicates that datagrams are not subject to an incoming interface check, but may be accepted on multiple interfaces (for example, in BIDIR-PIM).")
_IpMcastRouteTimeStamp_Type = TimeStamp
_IpMcastRouteTimeStamp_Object = MibTableColumn
ipMcastRouteTimeStamp = _IpMcastRouteTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 10),
    _IpMcastRouteTimeStamp_Type()
)
ipMcastRouteTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteTimeStamp.setDescription("The value of sysUpTime at which the multicast routing information represented by this entry was learned by the router. If this information was present at the most recent re- initialization of the local management subsystem, then this object contains a zero value.")
_IpMcastRouteExpiryTime_Type = TimeTicks
_IpMcastRouteExpiryTime_Object = MibTableColumn
ipMcastRouteExpiryTime = _IpMcastRouteExpiryTime_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 11),
    _IpMcastRouteExpiryTime_Type()
)
ipMcastRouteExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteExpiryTime.setDescription("The minimum amount of time remaining before this entry will be aged out. The value 0 indicates that the entry is not subject to aging. If ipMcastRouteNextHopState is pruned(1), this object represents the remaining time until the prune expires. If this timer expires, state reverts to forwarding(2). Otherwise, this object represents the time until this entry is removed from the table.")
_IpMcastRouteProtocol_Type = IANAipMRouteProtocol
_IpMcastRouteProtocol_Object = MibTableColumn
ipMcastRouteProtocol = _IpMcastRouteProtocol_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 12),
    _IpMcastRouteProtocol_Type()
)
ipMcastRouteProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteProtocol.setDescription("The multicast routing protocol via which this multicast forwarding entry was learned.")
_IpMcastRouteRtProtocol_Type = IANAipRouteProtocol
_IpMcastRouteRtProtocol_Object = MibTableColumn
ipMcastRouteRtProtocol = _IpMcastRouteRtProtocol_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 13),
    _IpMcastRouteRtProtocol_Type()
)
ipMcastRouteRtProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteRtProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteRtProtocol.setDescription("The routing mechanism via which the route used to find the upstream or parent interface for this multicast forwarding entry was learned.")
_IpMcastRouteRtAddressType_Type = InetAddressType
_IpMcastRouteRtAddressType_Object = MibTableColumn
ipMcastRouteRtAddressType = _IpMcastRouteRtAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 14),
    _IpMcastRouteRtAddressType_Type()
)
ipMcastRouteRtAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteRtAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteRtAddressType.setDescription("A value indicating the address family of the address contained in ipMcastRouteRtAddress.")
_IpMcastRouteRtAddress_Type = InetAddress
_IpMcastRouteRtAddress_Object = MibTableColumn
ipMcastRouteRtAddress = _IpMcastRouteRtAddress_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 15),
    _IpMcastRouteRtAddress_Type()
)
ipMcastRouteRtAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteRtAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteRtAddress.setDescription("The address portion of the route used to find the upstream or parent interface for this multicast forwarding entry. This address object is only significant up to ipMcastRouteRtPrefixLength bits. The remaining address bits are set to zero. For addresses of type ipv4z or ipv6z, the appended zone index is significant even though it lies beyond the prefix length. The use of these address types indicate that this forwarding state applies only within the given zone. Zone index zero is not valid in this table.")
_IpMcastRouteRtPrefixLength_Type = InetAddressPrefixLength
_IpMcastRouteRtPrefixLength_Object = MibTableColumn
ipMcastRouteRtPrefixLength = _IpMcastRouteRtPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 16),
    _IpMcastRouteRtPrefixLength_Type()
)
ipMcastRouteRtPrefixLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteRtPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteRtPrefixLength.setDescription("The length in bits of the mask associated with the route used to find the upstream or parent interface for this multicast forwarding entry. The InetAddressType is given by ipMcastRouteRtAddressType. For values 'ipv4' and 'ipv4z', this object must be in the range 4..32. For values 'ipv6' and 'ipv6z', this object must be in the range 8..128.")


class _IpMcastRouteRtType_Type(Integer32):
    """Custom type ipMcastRouteRtType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unicast", 1),
          ("multicast", 2))
    )


_IpMcastRouteRtType_Type.__name__ = "Integer32"
_IpMcastRouteRtType_Object = MibTableColumn
ipMcastRouteRtType = _IpMcastRouteRtType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 17),
    _IpMcastRouteRtType_Type()
)
ipMcastRouteRtType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteRtType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteRtType.setDescription("The reason the given route was placed in the (logical) multicast Routing Information Base (RIB). A value of unicast means that the route would normally be placed only in the unicast RIB, but was placed in the multicast RIB due (instead or in addition) to local configuration, such as when running PIM over RIP. A value of multicast means that the route was explicitly added to the multicast RIB by the routing protocol, such as the Distance Vector Multicast Routing Protocol (DVMRP) or Multiprotocol BGP.")
_IpMcastRouteOctets_Type = Counter64
_IpMcastRouteOctets_Object = MibTableColumn
ipMcastRouteOctets = _IpMcastRouteOctets_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 18),
    _IpMcastRouteOctets_Type()
)
ipMcastRouteOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteOctets.setDescription("The number of octets contained in IP datagrams that were received from these sources and addressed to this multicast group address, and which were forwarded by this router. Discontinuities in this monotonically increasing value occur at re-initialization of the management system. Discontinuities can also occur as a result of routes being removed and replaced, which can be detected by observing the value of ipMcastRouteTimeStamp.")
_IpMcastRoutePkts_Type = Counter64
_IpMcastRoutePkts_Object = MibTableColumn
ipMcastRoutePkts = _IpMcastRoutePkts_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 19),
    _IpMcastRoutePkts_Type()
)
ipMcastRoutePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRoutePkts.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRoutePkts.setDescription("The number of packets routed using this multicast route entry. Discontinuities in this monotonically increasing value occur at re-initialization of the management system. Discontinuities can also occur as a result of routes being removed and replaced, which can be detected by observing the value of ipMcastRouteTimeStamp.")
_IpMcastRouteTtlDropOctets_Type = Counter64
_IpMcastRouteTtlDropOctets_Object = MibTableColumn
ipMcastRouteTtlDropOctets = _IpMcastRouteTtlDropOctets_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 20),
    _IpMcastRouteTtlDropOctets_Type()
)
ipMcastRouteTtlDropOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteTtlDropOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteTtlDropOctets.setDescription("The number of octets contained in IP datagrams that this router has received from these sources and addressed to this multicast group address, which were dropped because the TTL (IPv4) or Hop Limit (IPv6) was decremented to zero, or to a value less than ipMcastInterfaceTtl for all next hops. Discontinuities in this monotonically increasing value occur at re-initialization of the management system. Discontinuities can also occur as a result of routes being removed and replaced, which can be detected by observing the value of ipMcastRouteTimeStamp.")
_IpMcastRouteTtlDropPackets_Type = Counter64
_IpMcastRouteTtlDropPackets_Object = MibTableColumn
ipMcastRouteTtlDropPackets = _IpMcastRouteTtlDropPackets_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 21),
    _IpMcastRouteTtlDropPackets_Type()
)
ipMcastRouteTtlDropPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteTtlDropPackets.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteTtlDropPackets.setDescription("The number of packets that this router has received from these sources and addressed to this multicast group address, which were dropped because the TTL (IPv4) or Hop Limit (IPv6) was decremented to zero, or to a value less than ipMcastInterfaceTtl for all next hops. Discontinuities in this monotonically increasing value occur at re-initialization of the management system. Discontinuities can also occur as a result of routes being removed and replaced, which can be detected by observing the value of ipMcastRouteTimeStamp.")
_IpMcastRouteDifferentInIfOctets_Type = Counter64
_IpMcastRouteDifferentInIfOctets_Object = MibTableColumn
ipMcastRouteDifferentInIfOctets = _IpMcastRouteDifferentInIfOctets_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 22),
    _IpMcastRouteDifferentInIfOctets_Type()
)
ipMcastRouteDifferentInIfOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteDifferentInIfOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteDifferentInIfOctets.setReference("RFC 4601 and RFC 5015")
if mibBuilder.loadTexts:
    ipMcastRouteDifferentInIfOctets.setDescription("The number of octets contained in IP datagrams that this router has received from these sources and addressed to this multicast group address, which were dropped because they were received on an unexpected interface. For RPF checking protocols (such as PIM-SM), these packets arrived on interfaces other than ipMcastRouteInIfIndex, and were dropped because of this failed RPF check. (RPF paths are 'Reverse Path Forwarding' paths; the unicast routes to the expected origin of multicast data flows). Other protocols may drop packets on an incoming interface check for different reasons (for example, BIDIR-PIM performs a DF check on receipt of packets). All packets dropped as a result of an incoming interface check are counted here. If this counter increases rapidly, this indicates a problem. A significant quantity of multicast data is arriving at this router on unexpected interfaces, and is not being forwarded. For guidance, if the rate of increase of this counter exceeds 1% of the rate of increase of ipMcastRouteOctets, then there are multicast routing problems that require investigation. Discontinuities in this monotonically increasing value occur at re-initialization of the management system. Discontinuities can also occur as a result of routes being removed and replaced, which can be detected by observing the value of ipMcastRouteTimeStamp.")
_IpMcastRouteDifferentInIfPackets_Type = Counter64
_IpMcastRouteDifferentInIfPackets_Object = MibTableColumn
ipMcastRouteDifferentInIfPackets = _IpMcastRouteDifferentInIfPackets_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 23),
    _IpMcastRouteDifferentInIfPackets_Type()
)
ipMcastRouteDifferentInIfPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteDifferentInIfPackets.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteDifferentInIfPackets.setReference("RFC 4601 and RFC 5015")
if mibBuilder.loadTexts:
    ipMcastRouteDifferentInIfPackets.setDescription("The number of packets which this router has received from these sources and addressed to this multicast group address, which were dropped because they were received on an unexpected interface. For RPF checking protocols (such as PIM-SM), these packets arrived on interfaces other than ipMcastRouteInIfIndex, and were dropped because of this failed RPF check. (RPF paths are 'Reverse Path Forwarding' path; the unicast routes to the expected origin of multicast data flows). Other protocols may drop packets on an incoming interface check for different reasons (for example, BIDIR-PIM performs a DF check on receipt of packets). All packets dropped as a result of an incoming interface check are counted here. If this counter increases rapidly, this indicates a problem. A significant quantity of multicast data is arriving at this router on unexpected interfaces, and is not being forwarded. For guidance, if the rate of increase of this counter exceeds 1% of the rate of increase of ipMcastRoutePkts, then there are multicast routing problems that require investigation. Discontinuities in this monotonically increasing value occur at re-initialization of the management system. Discontinuities can also occur as a result of routes being removed and replaced, which can be detected by observing the value of ipMcastRouteTimeStamp.")
_IpMcastRouteBps_Type = CounterBasedGauge64
_IpMcastRouteBps_Object = MibTableColumn
ipMcastRouteBps = _IpMcastRouteBps_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 5, 1, 24),
    _IpMcastRouteBps_Type()
)
ipMcastRouteBps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteBps.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteBps.setUnits("bits per second")
if mibBuilder.loadTexts:
    ipMcastRouteBps.setDescription("Bits per second forwarded by this router using this multicast routing entry. This value is a sample; it is the number of bits forwarded during the last whole 1 second sampling period. The value during the current 1 second sampling period is not made available until the period is completed. The quantity being sampled is the same as that measured by ipMcastRouteOctets. The units and the sampling method are different.")
_IpMcastRouteNextHopTable_Object = MibTable
ipMcastRouteNextHopTable = _IpMcastRouteNextHopTable_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6)
)
if mibBuilder.loadTexts:
    ipMcastRouteNextHopTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopTable.setDescription("The (conceptual) table containing information on the next-hops on outgoing interfaces for routing IP multicast datagrams. Each entry is one of a list of next-hops on outgoing interfaces for particular sources sending to a particular multicast group address.")
_IpMcastRouteNextHopEntry_Object = MibTableRow
ipMcastRouteNextHopEntry = _IpMcastRouteNextHopEntry_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1)
)
ipMcastRouteNextHopEntry.setIndexNames(
    (0, "IPMCAST-MIB", "ipMcastRouteNextHopGroupAddressType"),
    (0, "IPMCAST-MIB", "ipMcastRouteNextHopGroup"),
    (0, "IPMCAST-MIB", "ipMcastRouteNextHopGroupPrefixLength"),
    (0, "IPMCAST-MIB", "ipMcastRouteNextHopSourceAddressType"),
    (0, "IPMCAST-MIB", "ipMcastRouteNextHopSource"),
    (0, "IPMCAST-MIB", "ipMcastRouteNextHopSourcePrefixLength"),
    (0, "IPMCAST-MIB", "ipMcastRouteNextHopIfIndex"),
    (0, "IPMCAST-MIB", "ipMcastRouteNextHopAddressType"),
    (0, "IPMCAST-MIB", "ipMcastRouteNextHopAddress"),
)
if mibBuilder.loadTexts:
    ipMcastRouteNextHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopEntry.setDescription("An entry (conceptual row) in the list of next-hops on outgoing interfaces to which IP multicast datagrams from particular sources to an IP multicast group address are routed. OIDs are limited to 128 sub-identifiers, but this limit is not enforced by the syntax of this entry. In practice, this does not present a problem, because IP address types allowed by conformance statements do not exceed this limit.")
_IpMcastRouteNextHopGroupAddressType_Type = InetAddressType
_IpMcastRouteNextHopGroupAddressType_Object = MibTableColumn
ipMcastRouteNextHopGroupAddressType = _IpMcastRouteNextHopGroupAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 1),
    _IpMcastRouteNextHopGroupAddressType_Type()
)
ipMcastRouteNextHopGroupAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopGroupAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopGroupAddressType.setDescription("A value indicating the address family of the address contained in ipMcastRouteNextHopGroup. Legal values correspond to the subset of address families for which multicast forwarding is supported.")
_IpMcastRouteNextHopGroup_Type = InetAddress
_IpMcastRouteNextHopGroup_Object = MibTableColumn
ipMcastRouteNextHopGroup = _IpMcastRouteNextHopGroup_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 2),
    _IpMcastRouteNextHopGroup_Type()
)
ipMcastRouteNextHopGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopGroup.setDescription("The IP multicast group address which, when combined with the corresponding value specified in ipMcastRouteNextHopGroupPrefixLength, identifies the groups for which this entry contains multicast forwarding information. This address object is only significant up to ipMcastRouteNextHopGroupPrefixLength bits. The remaining address bits are set to zero. This is especially important for this index field, which is part of the index of this entry. Any non-zero bits would signify an entirely different entry. For addresses of type ipv4z or ipv6z, the appended zone index is significant even though it lies beyond the prefix length. The use of these address types indicate that this forwarding state applies only within the given zone. Zone index zero is not valid in this table.")
_IpMcastRouteNextHopGroupPrefixLength_Type = InetAddressPrefixLength
_IpMcastRouteNextHopGroupPrefixLength_Object = MibTableColumn
ipMcastRouteNextHopGroupPrefixLength = _IpMcastRouteNextHopGroupPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 3),
    _IpMcastRouteNextHopGroupPrefixLength_Type()
)
ipMcastRouteNextHopGroupPrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopGroupPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopGroupPrefixLength.setDescription("The length in bits of the mask which, when combined with the corresponding value of ipMcastRouteGroup, identifies the groups for which this entry contains multicast routing information. The InetAddressType is given by ipMcastRouteNextHopGroupAddressType. For values 'ipv4' and 'ipv4z', this object must be in the range 4..32. For values 'ipv6' and 'ipv6z', this object must be in the range 8..128.")
_IpMcastRouteNextHopSourceAddressType_Type = InetAddressType
_IpMcastRouteNextHopSourceAddressType_Object = MibTableColumn
ipMcastRouteNextHopSourceAddressType = _IpMcastRouteNextHopSourceAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 4),
    _IpMcastRouteNextHopSourceAddressType_Type()
)
ipMcastRouteNextHopSourceAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopSourceAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopSourceAddressType.setDescription("A value indicating the address family of the address contained in ipMcastRouteNextHopSource. A value of unknown(0) indicates a non-source-specific entry, corresponding to all sources in the group. Otherwise, the value MUST be the same as the value of ipMcastRouteNextHopGroupType.")
_IpMcastRouteNextHopSource_Type = InetAddress
_IpMcastRouteNextHopSource_Object = MibTableColumn
ipMcastRouteNextHopSource = _IpMcastRouteNextHopSource_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 5),
    _IpMcastRouteNextHopSource_Type()
)
ipMcastRouteNextHopSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopSource.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopSource.setDescription("The network address which, when combined with the corresponding value of the mask specified in ipMcastRouteNextHopSourcePrefixLength, identifies the sources for which this entry specifies a next-hop on an outgoing interface. This address object is only significant up to ipMcastRouteNextHopSourcePrefixLength bits. The remaining address bits are set to zero. This is especially important for this index field, which is part of the index of this entry. Any non-zero bits would signify an entirely different entry. For addresses of type ipv4z or ipv6z, the appended zone index is significant even though it lies beyond the prefix length. The use of these address types indicate that this source address applies only within the given zone. Zone index zero is not valid in this table.")
_IpMcastRouteNextHopSourcePrefixLength_Type = InetAddressPrefixLength
_IpMcastRouteNextHopSourcePrefixLength_Object = MibTableColumn
ipMcastRouteNextHopSourcePrefixLength = _IpMcastRouteNextHopSourcePrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 6),
    _IpMcastRouteNextHopSourcePrefixLength_Type()
)
ipMcastRouteNextHopSourcePrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopSourcePrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopSourcePrefixLength.setDescription("The length in bits of the mask which, when combined with the corresponding value specified in ipMcastRouteNextHopSource, identifies the sources for which this entry specifies a next-hop on an outgoing interface. The InetAddressType is given by ipMcastRouteNextHopSourceAddressType. For the value 'unknown', this object must be zero. For values 'ipv4' and 'ipv4z', this object must be in the range 4..32. For values 'ipv6' and 'ipv6z', this object must be in the range 8..128.")
_IpMcastRouteNextHopIfIndex_Type = InterfaceIndex
_IpMcastRouteNextHopIfIndex_Object = MibTableColumn
ipMcastRouteNextHopIfIndex = _IpMcastRouteNextHopIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 7),
    _IpMcastRouteNextHopIfIndex_Type()
)
ipMcastRouteNextHopIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopIfIndex.setDescription("The ifIndex value of the interface for the outgoing interface for this next-hop.")
_IpMcastRouteNextHopAddressType_Type = InetAddressType
_IpMcastRouteNextHopAddressType_Object = MibTableColumn
ipMcastRouteNextHopAddressType = _IpMcastRouteNextHopAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 8),
    _IpMcastRouteNextHopAddressType_Type()
)
ipMcastRouteNextHopAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopAddressType.setDescription("A value indicating the address family of the address contained in ipMcastRouteNextHopAddress.")
_IpMcastRouteNextHopAddress_Type = InetAddress
_IpMcastRouteNextHopAddress_Object = MibTableColumn
ipMcastRouteNextHopAddress = _IpMcastRouteNextHopAddress_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 9),
    _IpMcastRouteNextHopAddress_Type()
)
ipMcastRouteNextHopAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopAddress.setDescription("The address of the next-hop specific to this entry. For most interfaces, this is identical to ipMcastRouteNextHopGroup. Non-Broadcast Multi-Access (NBMA) interfaces, however, may have multiple next-hop addresses out a single outgoing interface.")


class _IpMcastRouteNextHopState_Type(Integer32):
    """Custom type ipMcastRouteNextHopState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("pruned", 1),
          ("forwarding", 2))
    )


_IpMcastRouteNextHopState_Type.__name__ = "Integer32"
_IpMcastRouteNextHopState_Object = MibTableColumn
ipMcastRouteNextHopState = _IpMcastRouteNextHopState_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 10),
    _IpMcastRouteNextHopState_Type()
)
ipMcastRouteNextHopState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopState.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopState.setDescription("An indication of whether the outgoing interface and next- hop represented by this entry is currently being used to forward IP datagrams. The value 'forwarding' indicates it is currently being used; the value 'pruned' indicates it is not.")
_IpMcastRouteNextHopTimeStamp_Type = TimeStamp
_IpMcastRouteNextHopTimeStamp_Object = MibTableColumn
ipMcastRouteNextHopTimeStamp = _IpMcastRouteNextHopTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 11),
    _IpMcastRouteNextHopTimeStamp_Type()
)
ipMcastRouteNextHopTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopTimeStamp.setDescription("The value of sysUpTime at which the multicast routing information represented by this entry was learned by the router. If this information was present at the most recent re- initialization of the local management subsystem, then this object contains a zero value.")
_IpMcastRouteNextHopExpiryTime_Type = TimeTicks
_IpMcastRouteNextHopExpiryTime_Object = MibTableColumn
ipMcastRouteNextHopExpiryTime = _IpMcastRouteNextHopExpiryTime_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 12),
    _IpMcastRouteNextHopExpiryTime_Type()
)
ipMcastRouteNextHopExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopExpiryTime.setDescription("The minimum amount of time remaining before this entry will be aged out. If ipMcastRouteNextHopState is pruned(1), the remaining time until the prune expires and the state reverts to forwarding(2). Otherwise, the remaining time until this entry is removed from the table. The time remaining may be copied from ipMcastRouteExpiryTime if the protocol in use for this entry does not specify next-hop timers. The value 0 indicates that the entry is not subject to aging.")


class _IpMcastRouteNextHopClosestMemberHops_Type(Unsigned32):
    """Custom type ipMcastRouteNextHopClosestMemberHops based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_IpMcastRouteNextHopClosestMemberHops_Type.__name__ = "Unsigned32"
_IpMcastRouteNextHopClosestMemberHops_Object = MibTableColumn
ipMcastRouteNextHopClosestMemberHops = _IpMcastRouteNextHopClosestMemberHops_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 13),
    _IpMcastRouteNextHopClosestMemberHops_Type()
)
ipMcastRouteNextHopClosestMemberHops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopClosestMemberHops.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopClosestMemberHops.setDescription("The minimum number of hops between this router and any member of this IP multicast group reached via this next-hop on this outgoing interface. Any IP multicast datagrams for the group that have a TTL (IPv4) or Hop Count (IPv6) less than this number of hops will not be forwarded to this next-hop. A value of 0 means all multicast datagrams are forwarded out the interface. A value of 256 means that no multicast datagrams are forwarded out the interface. This is an optimization applied by multicast routing protocols that explicitly track hop counts to downstream listeners. Multicast protocols that are not aware of hop counts to downstream listeners set this object to 0.")
_IpMcastRouteNextHopProtocol_Type = IANAipMRouteProtocol
_IpMcastRouteNextHopProtocol_Object = MibTableColumn
ipMcastRouteNextHopProtocol = _IpMcastRouteNextHopProtocol_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 14),
    _IpMcastRouteNextHopProtocol_Type()
)
ipMcastRouteNextHopProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopProtocol.setDescription("The routing mechanism via which this next-hop was learned.")
_IpMcastRouteNextHopOctets_Type = Counter64
_IpMcastRouteNextHopOctets_Object = MibTableColumn
ipMcastRouteNextHopOctets = _IpMcastRouteNextHopOctets_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 15),
    _IpMcastRouteNextHopOctets_Type()
)
ipMcastRouteNextHopOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopOctets.setDescription("The number of octets of multicast packets that have been forwarded using this route. Discontinuities in this monotonically increasing value occur at re-initialization of the management system. Discontinuities can also occur as a result of routes being removed and replaced, which can be detected by observing the value of ipMcastRouteNextHopTimeStamp.")
_IpMcastRouteNextHopPkts_Type = Counter64
_IpMcastRouteNextHopPkts_Object = MibTableColumn
ipMcastRouteNextHopPkts = _IpMcastRouteNextHopPkts_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 6, 1, 16),
    _IpMcastRouteNextHopPkts_Type()
)
ipMcastRouteNextHopPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopPkts.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastRouteNextHopPkts.setDescription("The number of packets which have been forwarded using this route. Discontinuities in this monotonically increasing value occur at re-initialization of the management system. Discontinuities can also occur as a result of routes being removed and replaced, which can be detected by observing the value of ipMcastRouteNextHopTimeStamp.")
_IpMcastBoundaryTable_Object = MibTable
ipMcastBoundaryTable = _IpMcastBoundaryTable_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7)
)
if mibBuilder.loadTexts:
    ipMcastBoundaryTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryTable.setReference("RFC 4007 Section 5")
if mibBuilder.loadTexts:
    ipMcastBoundaryTable.setDescription("The (conceptual) table listing the system's multicast scope zone boundaries.")
_IpMcastBoundaryEntry_Object = MibTableRow
ipMcastBoundaryEntry = _IpMcastBoundaryEntry_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7, 1)
)
ipMcastBoundaryEntry.setIndexNames(
    (0, "IPMCAST-MIB", "ipMcastBoundaryIfIndex"),
    (0, "IPMCAST-MIB", "ipMcastBoundaryAddressType"),
    (0, "IPMCAST-MIB", "ipMcastBoundaryAddress"),
    (0, "IPMCAST-MIB", "ipMcastBoundaryAddressPrefixLength"),
)
if mibBuilder.loadTexts:
    ipMcastBoundaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryEntry.setReference("RFC 2365 Section 5, RFC 4007 Section 5")
if mibBuilder.loadTexts:
    ipMcastBoundaryEntry.setDescription("An entry (conceptual row) describing one of this device's multicast scope zone boundaries. OIDs are limited to 128 sub-identifiers, but this limit is not enforced by the syntax of this entry. In practice, this does not present a problem, because IP address types allowed by conformance statements do not exceed this limit.")
_IpMcastBoundaryIfIndex_Type = InterfaceIndex
_IpMcastBoundaryIfIndex_Object = MibTableColumn
ipMcastBoundaryIfIndex = _IpMcastBoundaryIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7, 1, 1),
    _IpMcastBoundaryIfIndex_Type()
)
ipMcastBoundaryIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastBoundaryIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryIfIndex.setReference("RFC 2365 Section 5, RFC 4007 Section 5")
if mibBuilder.loadTexts:
    ipMcastBoundaryIfIndex.setDescription("The IfIndex value for the interface to which this boundary applies. Packets with a destination address in the associated address/mask range will not be forwarded over this interface. For IPv4, zone boundaries cut through links. Therefore, this is an external interface. This may be either a physical or virtual interface (tunnel, encapsulation, and so forth.) For IPv6, zone boundaries cut through nodes. Therefore, this is a virtual interface within the node. This is not an external interface, either real or virtual. Packets crossing this interface neither arrive at nor leave the node, but only move between zones within the node.")
_IpMcastBoundaryAddressType_Type = InetAddressType
_IpMcastBoundaryAddressType_Object = MibTableColumn
ipMcastBoundaryAddressType = _IpMcastBoundaryAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7, 1, 2),
    _IpMcastBoundaryAddressType_Type()
)
ipMcastBoundaryAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastBoundaryAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryAddressType.setDescription("A value indicating the address family of the address contained in ipMcastBoundaryAddress. Legal values correspond to the subset of address families for which multicast forwarding is supported.")
_IpMcastBoundaryAddress_Type = InetAddress
_IpMcastBoundaryAddress_Object = MibTableColumn
ipMcastBoundaryAddress = _IpMcastBoundaryAddress_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7, 1, 3),
    _IpMcastBoundaryAddress_Type()
)
ipMcastBoundaryAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastBoundaryAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryAddress.setDescription("The group address which, when combined with the corresponding value of ipMcastBoundaryAddressPrefixLength, identifies the group range for which the scoped boundary exists. Scoped IPv4 multicast address ranges must be prefixed by 239.0.0.0/8. Scoped IPv6 multicast address ranges are FF0x::/16, where x is a valid RFC 4291 multicast scope. An IPv6 address prefixed by FF1x::/16 is a non-permanently- assigned address. An IPv6 address prefixed by FF3x::/16 is a unicast-prefix-based multicast addresses. A zone boundary for FF0x::/16 implies an identical boundary for these other prefixes. No separate FF1x::/16 or FF3x::/16 entries exist in this table. This address object is only significant up to ipMcastBoundaryAddressPrefixLength bits. The remaining address bits are set to zero. This is especially important for this index field, which is part of the index of this entry. Any non-zero bits would signify an entirely different entry.")
_IpMcastBoundaryAddressPrefixLength_Type = InetAddressPrefixLength
_IpMcastBoundaryAddressPrefixLength_Object = MibTableColumn
ipMcastBoundaryAddressPrefixLength = _IpMcastBoundaryAddressPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7, 1, 4),
    _IpMcastBoundaryAddressPrefixLength_Type()
)
ipMcastBoundaryAddressPrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastBoundaryAddressPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryAddressPrefixLength.setDescription("The length in bits of the mask which when, combined with the corresponding value of ipMcastBoundaryAddress, identifies the group range for which the scoped boundary exists. The InetAddressType is given by ipMcastBoundaryAddressType. For values 'ipv4' and 'ipv4z', this object must be in the range 4..32. For values 'ipv6' and 'ipv6z', this object must be set to 16.")
_IpMcastBoundaryTimeStamp_Type = TimeStamp
_IpMcastBoundaryTimeStamp_Object = MibTableColumn
ipMcastBoundaryTimeStamp = _IpMcastBoundaryTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7, 1, 5),
    _IpMcastBoundaryTimeStamp_Type()
)
ipMcastBoundaryTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastBoundaryTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryTimeStamp.setDescription("The value of sysUpTime at which the multicast boundary information represented by this entry was learned by the router. If this information was present at the most recent re- initialization of the local management subsystem, then this object contains a zero value.")
_IpMcastBoundaryDroppedMcastOctets_Type = Counter64
_IpMcastBoundaryDroppedMcastOctets_Object = MibTableColumn
ipMcastBoundaryDroppedMcastOctets = _IpMcastBoundaryDroppedMcastOctets_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7, 1, 6),
    _IpMcastBoundaryDroppedMcastOctets_Type()
)
ipMcastBoundaryDroppedMcastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastBoundaryDroppedMcastOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryDroppedMcastOctets.setDescription("The number of octets of multicast packets that have been dropped as a result of this zone boundary configuration. Discontinuities in this monotonically increasing value occur at re-initialization of the management system. Discontinuities can also occur as a result of boundary configuration being removed and replaced, which can be detected by observing the value of ipMcastBoundaryTimeStamp.")
_IpMcastBoundaryDroppedMcastPkts_Type = Counter64
_IpMcastBoundaryDroppedMcastPkts_Object = MibTableColumn
ipMcastBoundaryDroppedMcastPkts = _IpMcastBoundaryDroppedMcastPkts_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7, 1, 7),
    _IpMcastBoundaryDroppedMcastPkts_Type()
)
ipMcastBoundaryDroppedMcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastBoundaryDroppedMcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryDroppedMcastPkts.setDescription("The number of multicast packets that have been dropped as a result of this zone boundary configuration. Discontinuities in this monotonically increasing value occur at re-initialization of the management system. Discontinuities can also occur as a result of boundary configuration being removed and replaced, which can be detected by observing the value of ipMcastBoundaryTimeStamp.")
_IpMcastBoundaryStatus_Type = RowStatus
_IpMcastBoundaryStatus_Object = MibTableColumn
ipMcastBoundaryStatus = _IpMcastBoundaryStatus_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7, 1, 8),
    _IpMcastBoundaryStatus_Type()
)
ipMcastBoundaryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMcastBoundaryStatus.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryStatus.setDescription("The status of this row, by which rows in this table can be created and destroyed. This status object can be set to active(1) without setting any other columnar objects in this entry. All writeable objects in this entry can be modified when the status of this entry is active(1).")


class _IpMcastBoundaryStorageType_Type(StorageType):
    """Custom type ipMcastBoundaryStorageType based on StorageType"""
    defaultValue = 3


_IpMcastBoundaryStorageType_Type.__name__ = "StorageType"
_IpMcastBoundaryStorageType_Object = MibTableColumn
ipMcastBoundaryStorageType = _IpMcastBoundaryStorageType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 7, 1, 9),
    _IpMcastBoundaryStorageType_Type()
)
ipMcastBoundaryStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMcastBoundaryStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastBoundaryStorageType.setDescription("The storage type for this row. Rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_IpMcastScopeNameTable_Object = MibTable
ipMcastScopeNameTable = _IpMcastScopeNameTable_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 8)
)
if mibBuilder.loadTexts:
    ipMcastScopeNameTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastScopeNameTable.setReference("RFC 4007 Section 4")
if mibBuilder.loadTexts:
    ipMcastScopeNameTable.setDescription("The (conceptual) table listing multicast scope names.")
_IpMcastScopeNameEntry_Object = MibTableRow
ipMcastScopeNameEntry = _IpMcastScopeNameEntry_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 8, 1)
)
ipMcastScopeNameEntry.setIndexNames(
    (0, "IPMCAST-MIB", "ipMcastScopeNameAddressType"),
    (0, "IPMCAST-MIB", "ipMcastScopeNameAddress"),
    (0, "IPMCAST-MIB", "ipMcastScopeNameAddressPrefixLength"),
    (0, "IPMCAST-MIB", "ipMcastScopeNameLanguage"),
)
if mibBuilder.loadTexts:
    ipMcastScopeNameEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastScopeNameEntry.setReference("RFC 4007 Section 4")
if mibBuilder.loadTexts:
    ipMcastScopeNameEntry.setDescription("An entry (conceptual row) that names a multicast address scope. OIDs are limited to 128 sub-identifiers, but this limit is not enforced by the syntax of this entry. In practice, this does not present a problem, because IP address types allowed by conformance statements do not exceed this limit.")
_IpMcastScopeNameAddressType_Type = InetAddressType
_IpMcastScopeNameAddressType_Object = MibTableColumn
ipMcastScopeNameAddressType = _IpMcastScopeNameAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 8, 1, 1),
    _IpMcastScopeNameAddressType_Type()
)
ipMcastScopeNameAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastScopeNameAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastScopeNameAddressType.setDescription("A value indicating the address family of the address contained in ipMcastScopeNameAddress. Legal values correspond to the subset of address families for which multicast forwarding is supported.")
_IpMcastScopeNameAddress_Type = InetAddress
_IpMcastScopeNameAddress_Object = MibTableColumn
ipMcastScopeNameAddress = _IpMcastScopeNameAddress_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 8, 1, 2),
    _IpMcastScopeNameAddress_Type()
)
ipMcastScopeNameAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastScopeNameAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastScopeNameAddress.setDescription("The group address which, when combined with the corresponding value of ipMcastScopeNameAddressPrefixLength, identifies the group range associated with the multicast scope. Scoped IPv4 multicast address ranges must be prefixed by 239.0.0.0/8. Scoped IPv6 multicast address ranges are FF0x::/16, where x is a valid RFC 4291 multicast scope. An IPv6 address prefixed by FF1x::/16 is a non-permanently- assigned address. An IPv6 address prefixed by FF3x::/16 is a unicast-prefix-based multicast addresses. A scope FF0x::/16 implies an identical scope name for these other prefixes. No separate FF1x::/16 or FF3x::/16 entries exist in this table. This address object is only significant up to ipMcastScopeNameAddressPrefixLength bits. The remaining address bits are set to zero. This is especially important for this index field, which is part of the index of this entry. Any non-zero bits would signify an entirely different entry.")
_IpMcastScopeNameAddressPrefixLength_Type = InetAddressPrefixLength
_IpMcastScopeNameAddressPrefixLength_Object = MibTableColumn
ipMcastScopeNameAddressPrefixLength = _IpMcastScopeNameAddressPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 8, 1, 3),
    _IpMcastScopeNameAddressPrefixLength_Type()
)
ipMcastScopeNameAddressPrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastScopeNameAddressPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastScopeNameAddressPrefixLength.setDescription("The length in bits of the mask which, when combined with the corresponding value of ipMcastScopeNameAddress, identifies the group range associated with the multicast scope. The InetAddressType is given by ipMcastScopeNameAddressType. For values 'ipv4' and 'ipv4z', this object must be in the range 4..32. For values 'ipv6' and 'ipv6z', this object must be set to 16.")
_IpMcastScopeNameLanguage_Type = LangTag
_IpMcastScopeNameLanguage_Object = MibTableColumn
ipMcastScopeNameLanguage = _IpMcastScopeNameLanguage_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 8, 1, 4),
    _IpMcastScopeNameLanguage_Type()
)
ipMcastScopeNameLanguage.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastScopeNameLanguage.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastScopeNameLanguage.setReference("RFC 4646")
if mibBuilder.loadTexts:
    ipMcastScopeNameLanguage.setDescription("Language tag associated with the scope name.")
_IpMcastScopeNameString_Type = SnmpAdminString
_IpMcastScopeNameString_Object = MibTableColumn
ipMcastScopeNameString = _IpMcastScopeNameString_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 8, 1, 5),
    _IpMcastScopeNameString_Type()
)
ipMcastScopeNameString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMcastScopeNameString.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastScopeNameString.setReference("RFC 2365, RFC 3306 Section 4, RFC 4291 Section 2.7")
if mibBuilder.loadTexts:
    ipMcastScopeNameString.setDescription("The textual name associated with the multicast scope. The value of this object should be suitable for displaying to end-users, such as when allocating a multicast address in this scope. When no name is specified, the default value of this object for IPv4 should be the string 239.x.x.x/y with x and y replaced with decimal values to describe the address and mask length associated with the scope. When no name is specified, the default value of this object for IPv6 should be the string FF0x::/16, with x replaced by the hexadecimal value for the RFC 4291 multicast scope. An IPv6 address prefixed by FF1x::/16 is a non-permanently- assigned address. An IPv6 address prefixed by FF3x::/16 is a unicast-prefix-based multicast addresses. A scope FF0x::/16 implies an identical scope name for these other prefixes. No separate FF1x::/16 or FF3x::/16 entries exist in this table.")


class _IpMcastScopeNameDefault_Type(TruthValue):
    """Custom type ipMcastScopeNameDefault based on TruthValue"""
    defaultValue = 2


_IpMcastScopeNameDefault_Type.__name__ = "TruthValue"
_IpMcastScopeNameDefault_Object = MibTableColumn
ipMcastScopeNameDefault = _IpMcastScopeNameDefault_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 8, 1, 6),
    _IpMcastScopeNameDefault_Type()
)
ipMcastScopeNameDefault.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMcastScopeNameDefault.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastScopeNameDefault.setDescription("If true, indicates a preference that the name in the following language should be used by applications if no name is available in a desired language.")
_IpMcastScopeNameStatus_Type = RowStatus
_IpMcastScopeNameStatus_Object = MibTableColumn
ipMcastScopeNameStatus = _IpMcastScopeNameStatus_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 8, 1, 7),
    _IpMcastScopeNameStatus_Type()
)
ipMcastScopeNameStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMcastScopeNameStatus.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastScopeNameStatus.setDescription("The status of this row, by which rows in this table can be created and destroyed. Before the row can be activated, the object ipMcastScopeNameString must be set to a valid value. All writeable objects in this entry can be modified when the status is active(1).")


class _IpMcastScopeNameStorageType_Type(StorageType):
    """Custom type ipMcastScopeNameStorageType based on StorageType"""
    defaultValue = 3


_IpMcastScopeNameStorageType_Type.__name__ = "StorageType"
_IpMcastScopeNameStorageType_Object = MibTableColumn
ipMcastScopeNameStorageType = _IpMcastScopeNameStorageType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 8, 1, 8),
    _IpMcastScopeNameStorageType_Type()
)
ipMcastScopeNameStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMcastScopeNameStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastScopeNameStorageType.setDescription("The storage type for this row. Rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_IpMcastLocalListenerTable_Object = MibTable
ipMcastLocalListenerTable = _IpMcastLocalListenerTable_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 9)
)
if mibBuilder.loadTexts:
    ipMcastLocalListenerTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastLocalListenerTable.setDescription("The (conceptual) table listing local applications or services that have joined multicast groups as listeners. Entries exist for all addresses in the multicast range for all applications and services as they are classified on this device.")
_IpMcastLocalListenerEntry_Object = MibTableRow
ipMcastLocalListenerEntry = _IpMcastLocalListenerEntry_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 9, 1)
)
ipMcastLocalListenerEntry.setIndexNames(
    (0, "IPMCAST-MIB", "ipMcastLocalListenerGroupAddressType"),
    (0, "IPMCAST-MIB", "ipMcastLocalListenerGroupAddress"),
    (0, "IPMCAST-MIB", "ipMcastLocalListenerSourceAddressType"),
    (0, "IPMCAST-MIB", "ipMcastLocalListenerSourceAddress"),
    (0, "IPMCAST-MIB", "ipMcastLocalListenerSourcePrefixLength"),
    (0, "IPMCAST-MIB", "ipMcastLocalListenerIfIndex"),
    (0, "IPMCAST-MIB", "ipMcastLocalListenerRunIndex"),
)
if mibBuilder.loadTexts:
    ipMcastLocalListenerEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastLocalListenerEntry.setDescription("An entry (conceptual row) identifying a local application or service that has joined a multicast group as a listener. OIDs are limited to 128 sub-identifiers, but this limit is not enforced by the syntax of this entry. In practice, this does not present a problem, because IP address types allowed by conformance statements do not exceed this limit.")
_IpMcastLocalListenerGroupAddressType_Type = InetAddressType
_IpMcastLocalListenerGroupAddressType_Object = MibTableColumn
ipMcastLocalListenerGroupAddressType = _IpMcastLocalListenerGroupAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 9, 1, 1),
    _IpMcastLocalListenerGroupAddressType_Type()
)
ipMcastLocalListenerGroupAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastLocalListenerGroupAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastLocalListenerGroupAddressType.setDescription("A value indicating the address family of the address contained in ipMcastLocalListenerGroupAddress. Legal values correspond to the subset of address families for which multicast is supported.")
_IpMcastLocalListenerGroupAddress_Type = InetAddress
_IpMcastLocalListenerGroupAddress_Object = MibTableColumn
ipMcastLocalListenerGroupAddress = _IpMcastLocalListenerGroupAddress_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 9, 1, 2),
    _IpMcastLocalListenerGroupAddress_Type()
)
ipMcastLocalListenerGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastLocalListenerGroupAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastLocalListenerGroupAddress.setDescription("The IP multicast group for which this entry specifies locally joined applications or services.")
_IpMcastLocalListenerSourceAddressType_Type = InetAddressType
_IpMcastLocalListenerSourceAddressType_Object = MibTableColumn
ipMcastLocalListenerSourceAddressType = _IpMcastLocalListenerSourceAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 9, 1, 3),
    _IpMcastLocalListenerSourceAddressType_Type()
)
ipMcastLocalListenerSourceAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastLocalListenerSourceAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastLocalListenerSourceAddressType.setDescription("A value indicating the address family of the address contained in ipMcastLocalListenerSource. A value of unknown(0) indicates a non-source-specific entry, corresponding to all sources in the group. Otherwise, the value MUST be the same as the value of ipMcastLocalListenerGroupAddressType.")
_IpMcastLocalListenerSourceAddress_Type = InetAddress
_IpMcastLocalListenerSourceAddress_Object = MibTableColumn
ipMcastLocalListenerSourceAddress = _IpMcastLocalListenerSourceAddress_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 9, 1, 4),
    _IpMcastLocalListenerSourceAddress_Type()
)
ipMcastLocalListenerSourceAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastLocalListenerSourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastLocalListenerSourceAddress.setDescription("The network address which, when combined with the corresponding value of the mask specified in ipMcastLocalListenerSourcePrefixLength, identifies the sources for which this entry specifies a local listener. This address object is only significant up to ipMcastLocalListenerSourcePrefixLength bits. The remaining address bits are set to zero. This is especially important for this index field, which is part of the index of this entry. Any non-zero bits would signify an entirely different entry. For addresses of type ipv4z or ipv6z, the appended zone index is significant even though it lies beyond the prefix length. The use of these address types indicate that this listener address applies only within the given zone. Zone index zero is not valid in this table.")
_IpMcastLocalListenerSourcePrefixLength_Type = InetAddressPrefixLength
_IpMcastLocalListenerSourcePrefixLength_Object = MibTableColumn
ipMcastLocalListenerSourcePrefixLength = _IpMcastLocalListenerSourcePrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 9, 1, 5),
    _IpMcastLocalListenerSourcePrefixLength_Type()
)
ipMcastLocalListenerSourcePrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastLocalListenerSourcePrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastLocalListenerSourcePrefixLength.setDescription("The length in bits of the mask which, when combined with the corresponding value specified in ipMcastLocalListenerSource, identifies the sources for which this entry specifies a local listener. The InetAddressType is given by ipMcastLocalListenerSourceAddressType. For the value 'unknown', this object must be zero. For values 'ipv4' and 'ipv4z', this object must be in the range 4..32. For values 'ipv6' and 'ipv6z', this object must be in the range 8..128.")
_IpMcastLocalListenerIfIndex_Type = InterfaceIndex
_IpMcastLocalListenerIfIndex_Object = MibTableColumn
ipMcastLocalListenerIfIndex = _IpMcastLocalListenerIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 9, 1, 6),
    _IpMcastLocalListenerIfIndex_Type()
)
ipMcastLocalListenerIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastLocalListenerIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastLocalListenerIfIndex.setDescription("The IfIndex value of the interface for which this entry specifies a local listener.")


class _IpMcastLocalListenerRunIndex_Type(Unsigned32):
    """Custom type ipMcastLocalListenerRunIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_IpMcastLocalListenerRunIndex_Type.__name__ = "Unsigned32"
_IpMcastLocalListenerRunIndex_Object = MibTableColumn
ipMcastLocalListenerRunIndex = _IpMcastLocalListenerRunIndex_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 9, 1, 7),
    _IpMcastLocalListenerRunIndex_Type()
)
ipMcastLocalListenerRunIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastLocalListenerRunIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastLocalListenerRunIndex.setReference("RFC 2287 sysApplRunIndex")
if mibBuilder.loadTexts:
    ipMcastLocalListenerRunIndex.setDescription("A unique value corresponding to a piece of software running on this router or host system. Where possible, this should be the system's native, unique identification number. This identifier is platform-specific. It may correspond to a process ID or application instance number. A value of zero indicates that the application instance(s) cannot be identified. A value of zero indicates that one or more unidentified applications have joined the specified multicast groups (for the specified sources) as listeners.")
_IpMcastZoneTable_Object = MibTable
ipMcastZoneTable = _IpMcastZoneTable_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 10)
)
if mibBuilder.loadTexts:
    ipMcastZoneTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastZoneTable.setReference("RFC 4007 Section 5")
if mibBuilder.loadTexts:
    ipMcastZoneTable.setDescription("The (conceptual) table listing scope zones on this device.")
_IpMcastZoneEntry_Object = MibTableRow
ipMcastZoneEntry = _IpMcastZoneEntry_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 10, 1)
)
ipMcastZoneEntry.setIndexNames(
    (0, "IPMCAST-MIB", "ipMcastZoneIndex"),
)
if mibBuilder.loadTexts:
    ipMcastZoneEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastZoneEntry.setReference("RFC 4007 Section 5")
if mibBuilder.loadTexts:
    ipMcastZoneEntry.setDescription("An entry (conceptual row) describing a scope zone on this device.")


class _IpMcastZoneIndex_Type(InetZoneIndex):
    """Custom type ipMcastZoneIndex based on InetZoneIndex"""
    subtypeSpec = InetZoneIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_IpMcastZoneIndex_Type.__name__ = "InetZoneIndex"
_IpMcastZoneIndex_Object = MibTableColumn
ipMcastZoneIndex = _IpMcastZoneIndex_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 10, 1, 1),
    _IpMcastZoneIndex_Type()
)
ipMcastZoneIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMcastZoneIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastZoneIndex.setDescription("This zone index uniquely identifies a zone on a device. Each zone is for a given scope. Scope-level information in this table is for the unique scope that corresponds to this zone. Zero is a special value used to request the default zone for a given scope. Zero is not a valid value for this object. To test whether ipMcastZoneIndex is the default zone for this scope, test whether ipMcastZoneIndex is equal to ipMcastZoneScopeDefaultZoneIndex.")


class _IpMcastZoneScopeDefaultZoneIndex_Type(InetZoneIndex):
    """Custom type ipMcastZoneScopeDefaultZoneIndex based on InetZoneIndex"""
    subtypeSpec = InetZoneIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_IpMcastZoneScopeDefaultZoneIndex_Type.__name__ = "InetZoneIndex"
_IpMcastZoneScopeDefaultZoneIndex_Object = MibTableColumn
ipMcastZoneScopeDefaultZoneIndex = _IpMcastZoneScopeDefaultZoneIndex_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 10, 1, 2),
    _IpMcastZoneScopeDefaultZoneIndex_Type()
)
ipMcastZoneScopeDefaultZoneIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastZoneScopeDefaultZoneIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastZoneScopeDefaultZoneIndex.setDescription("The default zone index for this scope. This is the zone that this device will use if the default (zero) zone is requested for this scope. Zero is not a valid value for this object.")
_IpMcastZoneScopeAddressType_Type = InetAddressType
_IpMcastZoneScopeAddressType_Object = MibTableColumn
ipMcastZoneScopeAddressType = _IpMcastZoneScopeAddressType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 10, 1, 3),
    _IpMcastZoneScopeAddressType_Type()
)
ipMcastZoneScopeAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastZoneScopeAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastZoneScopeAddressType.setDescription("The IP address type for which this scope zone exists.")
_IpMcastZoneScopeAddress_Type = InetAddress
_IpMcastZoneScopeAddress_Object = MibTableColumn
ipMcastZoneScopeAddress = _IpMcastZoneScopeAddress_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 10, 1, 4),
    _IpMcastZoneScopeAddress_Type()
)
ipMcastZoneScopeAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastZoneScopeAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastZoneScopeAddress.setReference("RFC 2365, RFC 3306 Section 4, RFC 4291 Section 2.7")
if mibBuilder.loadTexts:
    ipMcastZoneScopeAddress.setDescription("The multicast group address which, when combined with ipMcastZoneScopeAddressPrefixLength, gives the multicast address range for this scope. The InetAddressType is given by ipMcastZoneScopeAddressType. Scoped IPv4 multicast address ranges are prefixed by 239.0.0.0/8. Scoped IPv6 multicast address ranges are FF0x::/16, where x is a valid RFC 4291 multicast scope. An IPv6 address prefixed by FF1x::/16 is a non-permanently- assigned address. An IPv6 address prefixed by FF3x::/16 is a unicast-prefix-based multicast addresses. A scope FF0x::/16 implies an identical scope for these other prefixes. No separate FF1x::/16 or FF3x::/16 entries exist in this table. This address object is only significant up to ipMcastZoneScopeAddressPrefixLength bits. The remaining address bits are set to zero.")
_IpMcastZoneScopeAddressPrefixLength_Type = InetAddressPrefixLength
_IpMcastZoneScopeAddressPrefixLength_Object = MibTableColumn
ipMcastZoneScopeAddressPrefixLength = _IpMcastZoneScopeAddressPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 10, 1, 5),
    _IpMcastZoneScopeAddressPrefixLength_Type()
)
ipMcastZoneScopeAddressPrefixLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMcastZoneScopeAddressPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastZoneScopeAddressPrefixLength.setDescription("The length in bits of the mask which, when combined with ipMcastZoneScopeAddress, gives the multicast address prefix for this scope. The InetAddressType is given by ipMcastZoneScopeAddressType. For values 'ipv4' and 'ipv4z', this object must be in the range 4..32. For values 'ipv6' and 'ipv6z', this object must be set to 16.")


class _IpMcastDeviceConfigStorageType_Type(StorageType):
    """Custom type ipMcastDeviceConfigStorageType based on StorageType"""
    defaultValue = 3


_IpMcastDeviceConfigStorageType_Type.__name__ = "StorageType"
_IpMcastDeviceConfigStorageType_Object = MibScalar
ipMcastDeviceConfigStorageType = _IpMcastDeviceConfigStorageType_Object(
    (1, 3, 6, 1, 2, 1, 168, 1, 11),
    _IpMcastDeviceConfigStorageType_Type()
)
ipMcastDeviceConfigStorageType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ipMcastDeviceConfigStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastDeviceConfigStorageType.setDescription("The storage type used for the global IP multicast configuration of this device, comprised of the objects listed below. If this storage type takes the value 'permanent', write-access to the listed objects need not be allowed. The objects described by this storage type are: ipMcastEnabled.")
_IpMcastMIBConformance_ObjectIdentity = ObjectIdentity
ipMcastMIBConformance = _IpMcastMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 168, 2)
)
_IpMcastMIBCompliances_ObjectIdentity = ObjectIdentity
ipMcastMIBCompliances = _IpMcastMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 168, 2, 1)
)
_IpMcastMIBGroups_ObjectIdentity = ObjectIdentity
ipMcastMIBGroups = _IpMcastMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 168, 2, 2)
)

# Managed Objects groups

ipMcastMIBBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 1)
)
ipMcastMIBBasicGroup.setObjects(
      *(("IPMCAST-MIB", "ipMcastEnabled"),
        ("IPMCAST-MIB", "ipMcastRouteEntryCount"),
        ("IPMCAST-MIB", "ipMcastDeviceConfigStorageType"))
)
if mibBuilder.loadTexts:
    ipMcastMIBBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBBasicGroup.setDescription("A collection of objects to support basic management of IP Multicast protocols.")

ipMcastMIBSsmGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 2)
)
ipMcastMIBSsmGroup.setObjects(
      *(("IPMCAST-MIB", "ipMcastSsmRangeRowStatus"),
        ("IPMCAST-MIB", "ipMcastSsmRangeStorageType"))
)
if mibBuilder.loadTexts:
    ipMcastMIBSsmGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBSsmGroup.setDescription("A collection of objects to support management of Source- Specific Multicast routing.")

ipMcastMIBRouteGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 3)
)
ipMcastMIBRouteGroup.setObjects(
      *(("IPMCAST-MIB", "ipMcastInterfaceTtl"),
        ("IPMCAST-MIB", "ipMcastInterfaceRateLimit"),
        ("IPMCAST-MIB", "ipMcastInterfaceStorageType"),
        ("IPMCAST-MIB", "ipMcastRouteUpstreamNeighborType"),
        ("IPMCAST-MIB", "ipMcastRouteUpstreamNeighbor"),
        ("IPMCAST-MIB", "ipMcastRouteInIfIndex"),
        ("IPMCAST-MIB", "ipMcastRouteTimeStamp"),
        ("IPMCAST-MIB", "ipMcastRouteExpiryTime"),
        ("IPMCAST-MIB", "ipMcastRouteNextHopState"),
        ("IPMCAST-MIB", "ipMcastRouteNextHopTimeStamp"),
        ("IPMCAST-MIB", "ipMcastRouteNextHopExpiryTime"))
)
if mibBuilder.loadTexts:
    ipMcastMIBRouteGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBRouteGroup.setDescription("A collection of objects to support basic management of IP Multicast routing.")

ipMcastMIBRouteDiagnosticsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 4)
)
ipMcastMIBRouteDiagnosticsGroup.setObjects(
      *(("IPMCAST-MIB", "ipMcastRoutePkts"),
        ("IPMCAST-MIB", "ipMcastRouteTtlDropPackets"),
        ("IPMCAST-MIB", "ipMcastRouteDifferentInIfPackets"))
)
if mibBuilder.loadTexts:
    ipMcastMIBRouteDiagnosticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBRouteDiagnosticsGroup.setDescription("A collection of routing diagnostic packet counters.")

ipMcastMIBPktsOutGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 5)
)
ipMcastMIBPktsOutGroup.setObjects(
      *(("IPMCAST-MIB", "ipMcastRouteNextHopTimeStamp"),
        ("IPMCAST-MIB", "ipMcastRouteNextHopPkts"))
)
if mibBuilder.loadTexts:
    ipMcastMIBPktsOutGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBPktsOutGroup.setDescription("A collection of objects to support management of packet counters for each outgoing interface entry of a route.")

ipMcastMIBHopCountGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 6)
)
ipMcastMIBHopCountGroup.setObjects(
    ("IPMCAST-MIB", "ipMcastRouteNextHopClosestMemberHops")
)
if mibBuilder.loadTexts:
    ipMcastMIBHopCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBHopCountGroup.setDescription("A collection of objects to support management of the use of hop counts in IP Multicast routing.")

ipMcastMIBRouteOctetsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 7)
)
ipMcastMIBRouteOctetsGroup.setObjects(
      *(("IPMCAST-MIB", "ipMcastRouteTimeStamp"),
        ("IPMCAST-MIB", "ipMcastRouteOctets"),
        ("IPMCAST-MIB", "ipMcastRouteTtlDropOctets"),
        ("IPMCAST-MIB", "ipMcastRouteDifferentInIfOctets"),
        ("IPMCAST-MIB", "ipMcastRouteNextHopTimeStamp"),
        ("IPMCAST-MIB", "ipMcastRouteNextHopOctets"))
)
if mibBuilder.loadTexts:
    ipMcastMIBRouteOctetsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBRouteOctetsGroup.setDescription("A collection of objects to support management of octet counters for each forwarding entry.")

ipMcastMIBRouteBpsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 8)
)
ipMcastMIBRouteBpsGroup.setObjects(
    ("IPMCAST-MIB", "ipMcastRouteBps")
)
if mibBuilder.loadTexts:
    ipMcastMIBRouteBpsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBRouteBpsGroup.setDescription("A collection of objects to support sampling of data rate in bits per second for each forwarding entry.")

ipMcastMIBRouteProtoGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 9)
)
ipMcastMIBRouteProtoGroup.setObjects(
      *(("IPMCAST-MIB", "ipMcastRouteProtocol"),
        ("IPMCAST-MIB", "ipMcastRouteRtProtocol"),
        ("IPMCAST-MIB", "ipMcastRouteRtAddressType"),
        ("IPMCAST-MIB", "ipMcastRouteRtAddress"),
        ("IPMCAST-MIB", "ipMcastRouteRtPrefixLength"),
        ("IPMCAST-MIB", "ipMcastRouteRtType"),
        ("IPMCAST-MIB", "ipMcastRouteNextHopProtocol"))
)
if mibBuilder.loadTexts:
    ipMcastMIBRouteProtoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBRouteProtoGroup.setDescription("A collection of objects providing information on the relationship between multicast routing information and the IP Forwarding Table.")

ipMcastMIBLocalListenerGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 10)
)
ipMcastMIBLocalListenerGroup.setObjects(
    ("IPMCAST-MIB", "ipMcastLocalListenerRunIndex")
)
if mibBuilder.loadTexts:
    ipMcastMIBLocalListenerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBLocalListenerGroup.setDescription("A collection of objects to support management of local listeners on hosts or routers.")

ipMcastMIBBoundaryIfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 11)
)
ipMcastMIBBoundaryIfGroup.setObjects(
      *(("IPMCAST-MIB", "ipMcastBoundaryTimeStamp"),
        ("IPMCAST-MIB", "ipMcastBoundaryDroppedMcastOctets"),
        ("IPMCAST-MIB", "ipMcastBoundaryDroppedMcastPkts"),
        ("IPMCAST-MIB", "ipMcastBoundaryStatus"),
        ("IPMCAST-MIB", "ipMcastBoundaryStorageType"),
        ("IPMCAST-MIB", "ipMcastZoneScopeDefaultZoneIndex"),
        ("IPMCAST-MIB", "ipMcastZoneScopeAddressType"),
        ("IPMCAST-MIB", "ipMcastZoneScopeAddress"),
        ("IPMCAST-MIB", "ipMcastZoneScopeAddressPrefixLength"))
)
if mibBuilder.loadTexts:
    ipMcastMIBBoundaryIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBBoundaryIfGroup.setDescription("A collection of objects to support management of multicast scope zone boundaries.")

ipMcastMIBScopeNameGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 168, 2, 2, 12)
)
ipMcastMIBScopeNameGroup.setObjects(
      *(("IPMCAST-MIB", "ipMcastScopeNameString"),
        ("IPMCAST-MIB", "ipMcastScopeNameDefault"),
        ("IPMCAST-MIB", "ipMcastScopeNameStatus"),
        ("IPMCAST-MIB", "ipMcastScopeNameStorageType"))
)
if mibBuilder.loadTexts:
    ipMcastMIBScopeNameGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMcastMIBScopeNameGroup.setDescription("A collection of objects to support management of multicast address scope names.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ipMcastMIBComplianceHost = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 168, 2, 1, 1)
)
ipMcastMIBComplianceHost.setObjects(
      *(("IPMCAST-MIB", "ipMcastMIBLocalListenerGroup"),
        ("IPMCAST-MIB", "ipMcastMIBBasicGroup"))
)
if mibBuilder.loadTexts:
    ipMcastMIBComplianceHost.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ipMcastMIBComplianceHost.setDescription("The compliance statement for hosts supporting IPMCAST-MIB. Support for either InetAddressType ipv4 or ipv6 is mandatory; support for both InetAddressTypes ipv4 and ipv6 is optional. Support for types ipv4z and ipv6z is optional. -- OBJECT ipMcastLocalListenerGroupAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6. -- -- OBJECT ipMcastLocalListenerGroupAddress -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6. -- -- OBJECT ipMcastLocalListenerSourceAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6. -- -- OBJECT ipMcastLocalListenerSourceAddress -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6.")

ipMcastMIBComplianceRouter = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 168, 2, 1, 2)
)
ipMcastMIBComplianceRouter.setObjects(
      *(("IPMCAST-MIB", "ipMcastMIBRouteProtoGroup"),
        ("IPMCAST-MIB", "ipMcastMIBBasicGroup"),
        ("IPMCAST-MIB", "ipMcastMIBSsmGroup"),
        ("IPMCAST-MIB", "ipMcastMIBRouteGroup"))
)
if mibBuilder.loadTexts:
    ipMcastMIBComplianceRouter.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ipMcastMIBComplianceRouter.setDescription("The compliance statement for routers supporting IPMCAST-MIB. Support for either InetAddressType ipv4 or ipv6 is mandatory; support for both InetAddressTypes ipv4 and ipv6 is optional. Support for types ipv4z and ipv6z is optional. -- OBJECT ipMcastSsmRangeAddressType -- SYNTAX InetAddressType {ipv4(1), ipv6(2), ipv4z(3), -- ipv6z(4)} -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6. -- -- OBJECT ipMcastSsmRangeAddress -- SYNTAX InetAddress (SIZE (4|8|16|20)) -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6. -- -- OBJECT ipMcastRouteGroupAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6. -- -- OBJECT ipMcastRouteGroup -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6. -- -- OBJECT ipMcastRouteSourceAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6. -- -- OBJECT ipMcastRouteSource -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6. -- -- OBJECT ipMcastRouteNextHopGroupAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6. -- -- OBJECT ipMcastRouteNextHopGroup -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6. -- -- OBJECT ipMcastRouteNextHopSourceAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6. -- -- OBJECT ipMcastRouteNextHopSource -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6. -- -- OBJECT ipMcastRouteNextHopAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6. -- -- OBJECT ipMcastRouteNextHopAddress -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6.")

ipMcastMIBComplianceBorderRouter = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 168, 2, 1, 3)
)
ipMcastMIBComplianceBorderRouter.setObjects(
      *(("IPMCAST-MIB", "ipMcastMIBRouteProtoGroup"),
        ("IPMCAST-MIB", "ipMcastMIBBasicGroup"),
        ("IPMCAST-MIB", "ipMcastMIBSsmGroup"),
        ("IPMCAST-MIB", "ipMcastMIBRouteGroup"),
        ("IPMCAST-MIB", "ipMcastMIBBoundaryIfGroup"),
        ("IPMCAST-MIB", "ipMcastMIBScopeNameGroup"))
)
if mibBuilder.loadTexts:
    ipMcastMIBComplianceBorderRouter.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ipMcastMIBComplianceBorderRouter.setDescription("The compliance statement for routers on scope boundaries supporting IPMCAST-MIB. Support for either InetAddressType ipv4z or ipv6z is mandatory; support for both InetAddressTypes ipv4z and ipv6z is optional. -- OBJECT ipMcastSsmRangeAddressType -- SYNTAX InetAddressType {ipv4(1), ipv6(2), ipv4z(3), -- ipv6z(4)} -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6. -- -- OBJECT ipMcastSsmRangeAddress -- SYNTAX InetAddress (SIZE (4|8|16|20)) -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6. -- -- OBJECT ipMcastRouteGroupAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 or ipv6. -- -- OBJECT ipMcastRouteGroup -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 and ipv4z or ipv6 and ipv6z. -- -- OBJECT ipMcastRouteSourceAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 and ipv4z or ipv6 and ipv6z. -- -- OBJECT ipMcastRouteSource -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 and ipv4z or ipv6 and ipv6z. -- -- OBJECT ipMcastRouteNextHopGroupAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 and ipv4z or ipv6 and ipv6z. -- -- OBJECT ipMcastRouteNextHopGroup -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 and ipv4z or ipv6 and ipv6z. -- -- OBJECT ipMcastRouteNextHopSourceAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 and ipv4z or ipv6 and ipv6z. -- -- OBJECT ipMcastRouteNextHopSource -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 and ipv4z or ipv6 and ipv6z. -- -- OBJECT ipMcastRouteNextHopAddressType -- SYNTAX InetAddressType {unknown(0), ipv4(1), ipv6(2), -- ipv4z(3), ipv6z(4)} -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 and ipv4z or ipv6 and ipv6z. -- -- OBJECT ipMcastRouteNextHopAddress -- SYNTAX InetAddress (SIZE (0|4|8|16|20)) -- DESCRIPTION -- This compliance requires support for unknown and -- either ipv4 and ipv4z or ipv6 and ipv6z. -- -- OBJECT ipMcastBoundaryAddressType -- SYNTAX InetAddressType {ipv4(1), ipv6(2)} -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6. -- -- OBJECT ipMcastBoundaryAddress -- SYNTAX InetAddress (SIZE (4|16) -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6. -- -- OBJECT ipMcastScopeNameAddressType -- SYNTAX InetAddressType {ipv4(1), ipv6(2)} -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6. -- -- OBJECT ipMcastScopeNameAddress -- SYNTAX InetAddress (SIZE (4|16) -- DESCRIPTION -- This compliance requires support for ipv4 or ipv6.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IPMCAST-MIB",
    **{"ipMcastMIB": ipMcastMIB,
       "ipMcast": ipMcast,
       "ipMcastEnabled": ipMcastEnabled,
       "ipMcastRouteEntryCount": ipMcastRouteEntryCount,
       "ipMcastInterfaceTable": ipMcastInterfaceTable,
       "ipMcastInterfaceEntry": ipMcastInterfaceEntry,
       "ipMcastInterfaceIPVersion": ipMcastInterfaceIPVersion,
       "ipMcastInterfaceIfIndex": ipMcastInterfaceIfIndex,
       "ipMcastInterfaceTtl": ipMcastInterfaceTtl,
       "ipMcastInterfaceRateLimit": ipMcastInterfaceRateLimit,
       "ipMcastInterfaceStorageType": ipMcastInterfaceStorageType,
       "ipMcastSsmRangeTable": ipMcastSsmRangeTable,
       "ipMcastSsmRangeEntry": ipMcastSsmRangeEntry,
       "ipMcastSsmRangeAddressType": ipMcastSsmRangeAddressType,
       "ipMcastSsmRangeAddress": ipMcastSsmRangeAddress,
       "ipMcastSsmRangePrefixLength": ipMcastSsmRangePrefixLength,
       "ipMcastSsmRangeRowStatus": ipMcastSsmRangeRowStatus,
       "ipMcastSsmRangeStorageType": ipMcastSsmRangeStorageType,
       "ipMcastRouteTable": ipMcastRouteTable,
       "ipMcastRouteEntry": ipMcastRouteEntry,
       "ipMcastRouteGroupAddressType": ipMcastRouteGroupAddressType,
       "ipMcastRouteGroup": ipMcastRouteGroup,
       "ipMcastRouteGroupPrefixLength": ipMcastRouteGroupPrefixLength,
       "ipMcastRouteSourceAddressType": ipMcastRouteSourceAddressType,
       "ipMcastRouteSource": ipMcastRouteSource,
       "ipMcastRouteSourcePrefixLength": ipMcastRouteSourcePrefixLength,
       "ipMcastRouteUpstreamNeighborType": ipMcastRouteUpstreamNeighborType,
       "ipMcastRouteUpstreamNeighbor": ipMcastRouteUpstreamNeighbor,
       "ipMcastRouteInIfIndex": ipMcastRouteInIfIndex,
       "ipMcastRouteTimeStamp": ipMcastRouteTimeStamp,
       "ipMcastRouteExpiryTime": ipMcastRouteExpiryTime,
       "ipMcastRouteProtocol": ipMcastRouteProtocol,
       "ipMcastRouteRtProtocol": ipMcastRouteRtProtocol,
       "ipMcastRouteRtAddressType": ipMcastRouteRtAddressType,
       "ipMcastRouteRtAddress": ipMcastRouteRtAddress,
       "ipMcastRouteRtPrefixLength": ipMcastRouteRtPrefixLength,
       "ipMcastRouteRtType": ipMcastRouteRtType,
       "ipMcastRouteOctets": ipMcastRouteOctets,
       "ipMcastRoutePkts": ipMcastRoutePkts,
       "ipMcastRouteTtlDropOctets": ipMcastRouteTtlDropOctets,
       "ipMcastRouteTtlDropPackets": ipMcastRouteTtlDropPackets,
       "ipMcastRouteDifferentInIfOctets": ipMcastRouteDifferentInIfOctets,
       "ipMcastRouteDifferentInIfPackets": ipMcastRouteDifferentInIfPackets,
       "ipMcastRouteBps": ipMcastRouteBps,
       "ipMcastRouteNextHopTable": ipMcastRouteNextHopTable,
       "ipMcastRouteNextHopEntry": ipMcastRouteNextHopEntry,
       "ipMcastRouteNextHopGroupAddressType": ipMcastRouteNextHopGroupAddressType,
       "ipMcastRouteNextHopGroup": ipMcastRouteNextHopGroup,
       "ipMcastRouteNextHopGroupPrefixLength": ipMcastRouteNextHopGroupPrefixLength,
       "ipMcastRouteNextHopSourceAddressType": ipMcastRouteNextHopSourceAddressType,
       "ipMcastRouteNextHopSource": ipMcastRouteNextHopSource,
       "ipMcastRouteNextHopSourcePrefixLength": ipMcastRouteNextHopSourcePrefixLength,
       "ipMcastRouteNextHopIfIndex": ipMcastRouteNextHopIfIndex,
       "ipMcastRouteNextHopAddressType": ipMcastRouteNextHopAddressType,
       "ipMcastRouteNextHopAddress": ipMcastRouteNextHopAddress,
       "ipMcastRouteNextHopState": ipMcastRouteNextHopState,
       "ipMcastRouteNextHopTimeStamp": ipMcastRouteNextHopTimeStamp,
       "ipMcastRouteNextHopExpiryTime": ipMcastRouteNextHopExpiryTime,
       "ipMcastRouteNextHopClosestMemberHops": ipMcastRouteNextHopClosestMemberHops,
       "ipMcastRouteNextHopProtocol": ipMcastRouteNextHopProtocol,
       "ipMcastRouteNextHopOctets": ipMcastRouteNextHopOctets,
       "ipMcastRouteNextHopPkts": ipMcastRouteNextHopPkts,
       "ipMcastBoundaryTable": ipMcastBoundaryTable,
       "ipMcastBoundaryEntry": ipMcastBoundaryEntry,
       "ipMcastBoundaryIfIndex": ipMcastBoundaryIfIndex,
       "ipMcastBoundaryAddressType": ipMcastBoundaryAddressType,
       "ipMcastBoundaryAddress": ipMcastBoundaryAddress,
       "ipMcastBoundaryAddressPrefixLength": ipMcastBoundaryAddressPrefixLength,
       "ipMcastBoundaryTimeStamp": ipMcastBoundaryTimeStamp,
       "ipMcastBoundaryDroppedMcastOctets": ipMcastBoundaryDroppedMcastOctets,
       "ipMcastBoundaryDroppedMcastPkts": ipMcastBoundaryDroppedMcastPkts,
       "ipMcastBoundaryStatus": ipMcastBoundaryStatus,
       "ipMcastBoundaryStorageType": ipMcastBoundaryStorageType,
       "ipMcastScopeNameTable": ipMcastScopeNameTable,
       "ipMcastScopeNameEntry": ipMcastScopeNameEntry,
       "ipMcastScopeNameAddressType": ipMcastScopeNameAddressType,
       "ipMcastScopeNameAddress": ipMcastScopeNameAddress,
       "ipMcastScopeNameAddressPrefixLength": ipMcastScopeNameAddressPrefixLength,
       "ipMcastScopeNameLanguage": ipMcastScopeNameLanguage,
       "ipMcastScopeNameString": ipMcastScopeNameString,
       "ipMcastScopeNameDefault": ipMcastScopeNameDefault,
       "ipMcastScopeNameStatus": ipMcastScopeNameStatus,
       "ipMcastScopeNameStorageType": ipMcastScopeNameStorageType,
       "ipMcastLocalListenerTable": ipMcastLocalListenerTable,
       "ipMcastLocalListenerEntry": ipMcastLocalListenerEntry,
       "ipMcastLocalListenerGroupAddressType": ipMcastLocalListenerGroupAddressType,
       "ipMcastLocalListenerGroupAddress": ipMcastLocalListenerGroupAddress,
       "ipMcastLocalListenerSourceAddressType": ipMcastLocalListenerSourceAddressType,
       "ipMcastLocalListenerSourceAddress": ipMcastLocalListenerSourceAddress,
       "ipMcastLocalListenerSourcePrefixLength": ipMcastLocalListenerSourcePrefixLength,
       "ipMcastLocalListenerIfIndex": ipMcastLocalListenerIfIndex,
       "ipMcastLocalListenerRunIndex": ipMcastLocalListenerRunIndex,
       "ipMcastZoneTable": ipMcastZoneTable,
       "ipMcastZoneEntry": ipMcastZoneEntry,
       "ipMcastZoneIndex": ipMcastZoneIndex,
       "ipMcastZoneScopeDefaultZoneIndex": ipMcastZoneScopeDefaultZoneIndex,
       "ipMcastZoneScopeAddressType": ipMcastZoneScopeAddressType,
       "ipMcastZoneScopeAddress": ipMcastZoneScopeAddress,
       "ipMcastZoneScopeAddressPrefixLength": ipMcastZoneScopeAddressPrefixLength,
       "ipMcastDeviceConfigStorageType": ipMcastDeviceConfigStorageType,
       "ipMcastMIBConformance": ipMcastMIBConformance,
       "ipMcastMIBCompliances": ipMcastMIBCompliances,
       "ipMcastMIBComplianceHost": ipMcastMIBComplianceHost,
       "ipMcastMIBComplianceRouter": ipMcastMIBComplianceRouter,
       "ipMcastMIBComplianceBorderRouter": ipMcastMIBComplianceBorderRouter,
       "ipMcastMIBGroups": ipMcastMIBGroups,
       "ipMcastMIBBasicGroup": ipMcastMIBBasicGroup,
       "ipMcastMIBSsmGroup": ipMcastMIBSsmGroup,
       "ipMcastMIBRouteGroup": ipMcastMIBRouteGroup,
       "ipMcastMIBRouteDiagnosticsGroup": ipMcastMIBRouteDiagnosticsGroup,
       "ipMcastMIBPktsOutGroup": ipMcastMIBPktsOutGroup,
       "ipMcastMIBHopCountGroup": ipMcastMIBHopCountGroup,
       "ipMcastMIBRouteOctetsGroup": ipMcastMIBRouteOctetsGroup,
       "ipMcastMIBRouteBpsGroup": ipMcastMIBRouteBpsGroup,
       "ipMcastMIBRouteProtoGroup": ipMcastMIBRouteProtoGroup,
       "ipMcastMIBLocalListenerGroup": ipMcastMIBLocalListenerGroup,
       "ipMcastMIBBoundaryIfGroup": ipMcastMIBBoundaryIfGroup,
       "ipMcastMIBScopeNameGroup": ipMcastMIBScopeNameGroup}
)
