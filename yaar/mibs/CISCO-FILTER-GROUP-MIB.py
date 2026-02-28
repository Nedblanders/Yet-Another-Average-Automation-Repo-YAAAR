# SNMP MIB module (CISCO-FILTER-GROUP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FILTER-GROUP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:18:57 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoIpProtocol,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoIpProtocol")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 iso) = mibBuilder.importSymbols(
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
    "iso")

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoFilterGroupMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 474)
)
if mibBuilder.loadTexts:
    ciscoFilterGroupMIB.setRevisions(
        ("2005-04-27 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoFilterGroupMIB.setLastUpdated("200504270000Z")
if mibBuilder.loadTexts:
    ciscoFilterGroupMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoFilterGroupMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: ip-acl@cisco.com")
if mibBuilder.loadTexts:
    ciscoFilterGroupMIB.setDescription("The MIB module is for creating and configuring object groups to support packet filtering and access control on IP and other protocols. The cfgFilterGroupTable allows users to create delete, and get information about filter groups. Filter groups are uniquely identified by the group names. Filter groups can either be of network, protocol, service and icmp and filter group type cannot be changed once it has been created. The cfgFilterNetworkGroupTable is used for managing information about IP Addresses. The cfgFilterIpProtocolGroupTable is used for managing information about protocols. The cfgFilterIpServiceGroupTable is used for managing information about services(ports). The cfgFilterICMPGroupTable is used for managing information about ICMP protocol. The cfgFilterNestedGroupTable is used for supporting nesting of filter groups(i.e configuring filter groups inside the other filter groups). Terminologies used: ICMP - Internet Control Message Protocol.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CfgFilterGroupName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the filter group. Filter group provides a name for combining multiple types of objects of same category. The object value shall be an alphanumeric string."


# MIB Managed Objects in the order of their OIDs

_CiscoFilterGroupMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoFilterGroupMIBNotifs = _CiscoFilterGroupMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 0)
)
_CiscoFilterGroupMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFilterGroupMIBObjects = _CiscoFilterGroupMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1)
)
_CfgFilterConfig_ObjectIdentity = ObjectIdentity
cfgFilterConfig = _CfgFilterConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1)
)
_CfgFilterGroupTable_Object = MibTable
cfgFilterGroupTable = _CfgFilterGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cfgFilterGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterGroupTable.setDescription("This table is used for creating/deleting filter groups. A filter group allows grouping of filter objects of same type. Filter group is identified by a name and this group can be used in other tables to simplify filter creation. Filter objects are Internet addresses, Internet Address masks, protocols, ports(services) and ICMP types.")
_CfgFilterGroupEntry_Object = MibTableRow
cfgFilterGroupEntry = _CfgFilterGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 1, 1)
)
cfgFilterGroupEntry.setIndexNames(
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterGroupName"),
)
if mibBuilder.loadTexts:
    cfgFilterGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterGroupEntry.setDescription("An entry in filter group table. Each entry contains information such as filter group type, filter description.")
_CfgFilterGroupName_Type = CfgFilterGroupName
_CfgFilterGroupName_Object = MibTableColumn
cfgFilterGroupName = _CfgFilterGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 1, 1, 1),
    _CfgFilterGroupName_Type()
)
cfgFilterGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfgFilterGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterGroupName.setDescription("This object identifies unique name for the filter group.")


class _CfgFilterGroupType_Type(Integer32):
    """Custom type cfgFilterGroupType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("network", 1),
          ("ipProtocol", 2),
          ("ipService", 3),
          ("icmp", 4))
    )


_CfgFilterGroupType_Type.__name__ = "Integer32"
_CfgFilterGroupType_Object = MibTableColumn
cfgFilterGroupType = _CfgFilterGroupType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 1, 1, 2),
    _CfgFilterGroupType_Type()
)
cfgFilterGroupType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterGroupType.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterGroupType.setDescription("This object identifies the type of the filter group. The possible values are: network (1) : specifies network group. This group contains information on the IP address and address mask. This information is available in cfgFilterNetworkGroupTable. ipProtocol (2) : specifies IP protocol group. This group contains protocol value. This information is available in cfgFilterIpProtocolGroupTable. ipService (3) : specifies IP service group. This group contains information on UDP/TCP port. This information is available in cfgFilterIpServiceGroupTable. icmp (4) : specifies the ICMP group. This group contains information on ICMP Message Type and ICMP message code. This information is available in cfgFilterICMPGroupTable. The value of this object cannot be changed when cfgFilterGroupRowStatus is 'active'.")


class _CfgFilterGroupDescription_Type(SnmpAdminString):
    """Custom type cfgFilterGroupDescription based on SnmpAdminString"""
    defaultValue = OctetString("")


_CfgFilterGroupDescription_Type.__name__ = "SnmpAdminString"
_CfgFilterGroupDescription_Object = MibTableColumn
cfgFilterGroupDescription = _CfgFilterGroupDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 1, 1, 3),
    _CfgFilterGroupDescription_Type()
)
cfgFilterGroupDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterGroupDescription.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterGroupDescription.setDescription("This object is used for configuring description for the filter group.")


class _CfgFilterGroupStorageType_Type(StorageType):
    """Custom type cfgFilterGroupStorageType based on StorageType"""
    defaultValue = 3


_CfgFilterGroupStorageType_Type.__name__ = "StorageType"
_CfgFilterGroupStorageType_Object = MibTableColumn
cfgFilterGroupStorageType = _CfgFilterGroupStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 1, 1, 4),
    _CfgFilterGroupStorageType_Type()
)
cfgFilterGroupStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterGroupStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterGroupStorageType.setDescription("The storage type for this conceptual row.")
_CfgFilterGroupRowStatus_Type = RowStatus
_CfgFilterGroupRowStatus_Object = MibTableColumn
cfgFilterGroupRowStatus = _CfgFilterGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 1, 1, 5),
    _CfgFilterGroupRowStatus_Type()
)
cfgFilterGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterGroupRowStatus.setDescription("This object is used for adding/deleting entries in this table. This object can be set to 'active' only if cfgFilterGroupType is configured for the row.")
_CfgFilterNetworkGroupTable_Object = MibTable
cfgFilterNetworkGroupTable = _CfgFilterNetworkGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cfgFilterNetworkGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNetworkGroupTable.setDescription("This table is used for adding/deleting network filter group. A network filter group is used to specify host IP addresses or subnet ranges. This is applicable only for the cfgFilterGroupType value of 'network'.")
_CfgFilterNetworkGroupEntry_Object = MibTableRow
cfgFilterNetworkGroupEntry = _CfgFilterNetworkGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 2, 1)
)
cfgFilterNetworkGroupEntry.setIndexNames(
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterGroupName"),
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterNetworkGroupIndex"),
)
if mibBuilder.loadTexts:
    cfgFilterNetworkGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNetworkGroupEntry.setDescription("An entry in network filter group table. Each entry contains information on the IP address and the mask value that can be used in filtering the packet. Multiple entries with the same value of cfgFilterGroupName belong to the same network filter group.")
_CfgFilterNetworkGroupIndex_Type = Unsigned32
_CfgFilterNetworkGroupIndex_Object = MibTableColumn
cfgFilterNetworkGroupIndex = _CfgFilterNetworkGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 2, 1, 1),
    _CfgFilterNetworkGroupIndex_Type()
)
cfgFilterNetworkGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfgFilterNetworkGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNetworkGroupIndex.setDescription("This object identifies an unique entry for a network filter group.")
_CfgFilterNetworkAddressType_Type = InetAddressType
_CfgFilterNetworkAddressType_Object = MibTableColumn
cfgFilterNetworkAddressType = _CfgFilterNetworkAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 2, 1, 2),
    _CfgFilterNetworkAddressType_Type()
)
cfgFilterNetworkAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterNetworkAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNetworkAddressType.setDescription("This is the internet address type of for the cfgFilterNetworkAddress and cfgFilterNetworkMask. The value of this object cannot be changed when cfgFilterGroupRowStatus is 'active'.")


class _CfgFilterNetworkAddress_Type(InetAddress):
    """Custom type cfgFilterNetworkAddress based on InetAddress"""
    defaultValue = OctetString("0")


_CfgFilterNetworkAddress_Type.__name__ = "InetAddress"
_CfgFilterNetworkAddress_Object = MibTableColumn
cfgFilterNetworkAddress = _CfgFilterNetworkAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 2, 1, 3),
    _CfgFilterNetworkAddress_Type()
)
cfgFilterNetworkAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterNetworkAddress.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNetworkAddress.setDescription("The source/destination internet address to be configured. A value of zero causes all source/destination address to match in an IP filter where this group is used. The object value has to be consistent with the type specified in cfgFilterNetworkAddressType.")


class _CfgFilterNetworkMask_Type(InetAddress):
    """Custom type cfgFilterNetworkMask based on InetAddress"""
    defaultHexValue = "ffffffff"


_CfgFilterNetworkMask_Type.__name__ = "InetAddress"
_CfgFilterNetworkMask_Object = MibTableColumn
cfgFilterNetworkMask = _CfgFilterNetworkMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 2, 1, 4),
    _CfgFilterNetworkMask_Type()
)
cfgFilterNetworkMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterNetworkMask.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNetworkMask.setDescription("This is the wild card mask for the cfgFilterNetworkAddress bits that must match. Presence of 0 bits in the mask indicate that corresponding bits in the cfgFilterNetworkAddress must match in order for the matching to be successful, and 1 bits are don't care bits in the matching. A value of zero causes only IP packets of source and destination address the same as cfgFilterNetworkAddress to match. This object value has to be consistent with the type specified in cfgFilterNetworkAddressType.")


class _CfgFilterNetworkStorageType_Type(StorageType):
    """Custom type cfgFilterNetworkStorageType based on StorageType"""
    defaultValue = 3


_CfgFilterNetworkStorageType_Type.__name__ = "StorageType"
_CfgFilterNetworkStorageType_Object = MibTableColumn
cfgFilterNetworkStorageType = _CfgFilterNetworkStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 2, 1, 5),
    _CfgFilterNetworkStorageType_Type()
)
cfgFilterNetworkStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterNetworkStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNetworkStorageType.setDescription("The storage type for this conceptual row.")
_CfgFilterNetworkRowStatus_Type = RowStatus
_CfgFilterNetworkRowStatus_Object = MibTableColumn
cfgFilterNetworkRowStatus = _CfgFilterNetworkRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 2, 1, 6),
    _CfgFilterNetworkRowStatus_Type()
)
cfgFilterNetworkRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterNetworkRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNetworkRowStatus.setDescription("This object is used for adding/deleting entries in this table. This object can be set to 'active' only with valid value for cfgFilterNetworkAddressType object.")
_CfgFilterIpProtocolGroupTable_Object = MibTable
cfgFilterIpProtocolGroupTable = _CfgFilterIpProtocolGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cfgFilterIpProtocolGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolGroupTable.setDescription("This table is used for adding/deleting protocol filter group. A protocol filter group is used to specify protocol(s). This is applicable only for the cfgFilterGroupType value of 'ipProtocol'.")
_CfgFilterIpProtocolGroupEntry_Object = MibTableRow
cfgFilterIpProtocolGroupEntry = _CfgFilterIpProtocolGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 3, 1)
)
cfgFilterIpProtocolGroupEntry.setIndexNames(
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterGroupName"),
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterIpProtocolGroupIndex"),
)
if mibBuilder.loadTexts:
    cfgFilterIpProtocolGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolGroupEntry.setDescription("Each entry is an IP Protocol traffic filter within an IP filter profile. Entries with the same cfgFilterGroupName belong to the same protocol filter group.")
_CfgFilterIpProtocolGroupIndex_Type = Unsigned32
_CfgFilterIpProtocolGroupIndex_Object = MibTableColumn
cfgFilterIpProtocolGroupIndex = _CfgFilterIpProtocolGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 3, 1, 1),
    _CfgFilterIpProtocolGroupIndex_Type()
)
cfgFilterIpProtocolGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolGroupIndex.setDescription("This index uniquely identifies the entries in this table.")


class _CfgFilterIpProtocolNumber_Type(CiscoIpProtocol):
    """Custom type cfgFilterIpProtocolNumber based on CiscoIpProtocol"""
    defaultValue = 0


_CfgFilterIpProtocolNumber_Type.__name__ = "CiscoIpProtocol"
_CfgFilterIpProtocolNumber_Object = MibTableColumn
cfgFilterIpProtocolNumber = _CfgFilterIpProtocolNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 3, 1, 2),
    _CfgFilterIpProtocolNumber_Type()
)
cfgFilterIpProtocolNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolNumber.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolNumber.setReference("RFC-790, ASSIGNED NUMBERS, September 1981, Section INTERNET PROTOCOL NUMBERS.")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolNumber.setDescription("This object identifies the internet protocol number in the packets. These IP protocol numbers are defined in the Network Group Request For Comments(RFC) documents. For example, Cisco commonly used protocol includes: 1 - Internet Control Message Protocol (ICMP) 2 - Internet Gateway Message Protocol (IGMP) 4 - IP in IP tunneling 6 - Transmission Control Protocol (TCP) 9 - Cisco's IGRP routing protocol (IGRP) 17 - User Datagram Protocol (UDP) 47 - Cisco's GRE tunneling (GRE) 50 - Encapsulation Security Payload 51 - Authentication Header Protocol 88 - Cisco's EIGRP routing protocol 89 - OSPF routing protocol 94 - KA9Q NOS compatible IP over IP tunneling 103 - Protocol Independent Multicast 108 - Payload Compression Protocol.")


class _CfgFilterIpProtocolStorageType_Type(StorageType):
    """Custom type cfgFilterIpProtocolStorageType based on StorageType"""
    defaultValue = 3


_CfgFilterIpProtocolStorageType_Type.__name__ = "StorageType"
_CfgFilterIpProtocolStorageType_Object = MibTableColumn
cfgFilterIpProtocolStorageType = _CfgFilterIpProtocolStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 3, 1, 3),
    _CfgFilterIpProtocolStorageType_Type()
)
cfgFilterIpProtocolStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolStorageType.setDescription("The storage type for this conceptual row.")
_CfgFilterIpProtocolGroupRowStatus_Type = RowStatus
_CfgFilterIpProtocolGroupRowStatus_Object = MibTableColumn
cfgFilterIpProtocolGroupRowStatus = _CfgFilterIpProtocolGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 3, 1, 4),
    _CfgFilterIpProtocolGroupRowStatus_Type()
)
cfgFilterIpProtocolGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpProtocolGroupRowStatus.setDescription("This object is used for adding/deleting entries in this table. This object can be set to 'active' only with valid value for cfgFilterIpProtocolNumber object.")
_CfgFilterIpServiceGroupTable_Object = MibTable
cfgFilterIpServiceGroupTable = _CfgFilterIpServiceGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cfgFilterIpServiceGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpServiceGroupTable.setDescription("This table is used for adding/deleting service filter group. A service filter group is used to specify specific or ranges of TCP/UDP ports to be defined. This filter group can be used as either the source port(s) or destination port(s) in the associated cfgFilterExtTable. This is applicable only for the cfgFilterGroupType value of 'ipService'.")
_CfgFilterIpServiceGroupEntry_Object = MibTableRow
cfgFilterIpServiceGroupEntry = _CfgFilterIpServiceGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 4, 1)
)
cfgFilterIpServiceGroupEntry.setIndexNames(
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterGroupName"),
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterIpServiceGroupIndex"),
)
if mibBuilder.loadTexts:
    cfgFilterIpServiceGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpServiceGroupEntry.setDescription("Each entry is an IP Protocol traffic filter within an IP filter profile. Entries with the same cfgFilterGroupName belong to the same protocol filter group.")
_CfgFilterIpServiceGroupIndex_Type = Unsigned32
_CfgFilterIpServiceGroupIndex_Object = MibTableColumn
cfgFilterIpServiceGroupIndex = _CfgFilterIpServiceGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 4, 1, 1),
    _CfgFilterIpServiceGroupIndex_Type()
)
cfgFilterIpServiceGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfgFilterIpServiceGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpServiceGroupIndex.setDescription("This index uniquely identifies the entries in this table.")


class _CfgFilterIpServiceType_Type(Integer32):
    """Custom type cfgFilterIpServiceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("tcp", 1),
          ("udp", 2),
          ("tcpUdp", 3))
    )


_CfgFilterIpServiceType_Type.__name__ = "Integer32"
_CfgFilterIpServiceType_Object = MibTableColumn
cfgFilterIpServiceType = _CfgFilterIpServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 4, 1, 2),
    _CfgFilterIpServiceType_Type()
)
cfgFilterIpServiceType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterIpServiceType.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpServiceType.setDescription("This object identifies the protocol type of the port for this group. The possible value(s) are : tcp(1) : TCP port. udp(2) : UDP port. tcpUdp(3) : TCP/UDP port. This value is applicable for a port which is same for both TCP and UDP.")


class _CfgFilterIpServicePortLow_Type(InetPortNumber):
    """Custom type cfgFilterIpServicePortLow based on InetPortNumber"""
    defaultValue = 0


_CfgFilterIpServicePortLow_Type.__name__ = "InetPortNumber"
_CfgFilterIpServicePortLow_Object = MibTableColumn
cfgFilterIpServicePortLow = _CfgFilterIpServicePortLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 4, 1, 3),
    _CfgFilterIpServicePortLow_Type()
)
cfgFilterIpServicePortLow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterIpServicePortLow.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpServicePortLow.setDescription("This object identifies the source or destination port number. This is the inclusive lower bound of the transport-layer source/destination port range that is to be matched in the filter where this group is defined. This value must be equal to or less than the value specified for this entry in cfgFilterServicePortHigh.")


class _CfgFilterIpServicePortHigh_Type(InetPortNumber):
    """Custom type cfgFilterIpServicePortHigh based on InetPortNumber"""
    defaultValue = 65535


_CfgFilterIpServicePortHigh_Type.__name__ = "InetPortNumber"
_CfgFilterIpServicePortHigh_Object = MibTableColumn
cfgFilterIpServicePortHigh = _CfgFilterIpServicePortHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 4, 1, 4),
    _CfgFilterIpServicePortHigh_Type()
)
cfgFilterIpServicePortHigh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterIpServicePortHigh.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpServicePortHigh.setDescription("This object identifies the source or destination port number. This is the inclusive upper bound of the transport-layer source/destination port range that is to be matched in the filter where this group is defined. This value must be equal to or greater than the value specified for this entry in cfgFilterServicePortLow. If this value is '0', the udp or tcp port number is ignored during matching.")


class _CfgFilterIpServiceStorageType_Type(StorageType):
    """Custom type cfgFilterIpServiceStorageType based on StorageType"""
    defaultValue = 3


_CfgFilterIpServiceStorageType_Type.__name__ = "StorageType"
_CfgFilterIpServiceStorageType_Object = MibTableColumn
cfgFilterIpServiceStorageType = _CfgFilterIpServiceStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 4, 1, 5),
    _CfgFilterIpServiceStorageType_Type()
)
cfgFilterIpServiceStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterIpServiceStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpServiceStorageType.setDescription("The storage type for this conceptual row.")
_CfgFilterIpServiceGroupRowStatus_Type = RowStatus
_CfgFilterIpServiceGroupRowStatus_Object = MibTableColumn
cfgFilterIpServiceGroupRowStatus = _CfgFilterIpServiceGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 4, 1, 6),
    _CfgFilterIpServiceGroupRowStatus_Type()
)
cfgFilterIpServiceGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterIpServiceGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterIpServiceGroupRowStatus.setDescription("This object is used for adding/deleting entries in this table. This object can be set to 'active' only with valid value for cfgFilterIpServiceType object.")
_CfgFilterICMPGroupTable_Object = MibTable
cfgFilterICMPGroupTable = _CfgFilterICMPGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cfgFilterICMPGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterICMPGroupTable.setDescription("This table contains lists of filters for ICMP Type filter group. An ICMP Type filter group can be configured with multiple entries each representing the ICMP message types and ICMP message code. This is applicable only for the cfgFilterGroupType value of 'icmp'.")
_CfgFilterICMPGroupEntry_Object = MibTableRow
cfgFilterICMPGroupEntry = _CfgFilterICMPGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 5, 1)
)
cfgFilterICMPGroupEntry.setIndexNames(
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterGroupName"),
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterICMPGroupIndex"),
)
if mibBuilder.loadTexts:
    cfgFilterICMPGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterICMPGroupEntry.setDescription("An entry in ICMP filter group table. Each entry contains information on the ICMP message type and ICMP code. Multiple Entries with the same value of cfgFilterGroupName belong to the same ICMP filter group.")
_CfgFilterICMPGroupIndex_Type = Unsigned32
_CfgFilterICMPGroupIndex_Object = MibTableColumn
cfgFilterICMPGroupIndex = _CfgFilterICMPGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 5, 1, 1),
    _CfgFilterICMPGroupIndex_Type()
)
cfgFilterICMPGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfgFilterICMPGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterICMPGroupIndex.setDescription("This index identifies an unique entry in this table.")


class _CfgFilterICMPType_Type(Integer32):
    """Custom type cfgFilterICMPType based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_CfgFilterICMPType_Type.__name__ = "Integer32"
_CfgFilterICMPType_Object = MibTableColumn
cfgFilterICMPType = _CfgFilterICMPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 5, 1, 2),
    _CfgFilterICMPType_Type()
)
cfgFilterICMPType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterICMPType.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterICMPType.setReference("RFC-792 INTERNET CONTROL MESSAGE PROTOCOL")
if mibBuilder.loadTexts:
    cfgFilterICMPType.setDescription("This object specifies the ICMP message type to be configured in ICMP filter group. Setting this object to '-1' will make the filtering match any ICMP message type. Some of the commonly used ICMP Message types are: 0 - Echo Reply 3 - Destination Unreachable 4 - Source Quench 5 - Redirect 8 - Echo 11 - Time Exceeded 12 - Parameter Problem 13 - Timestamp 14 - Timestamp Reply 15 - Information Request 16 - Information Reply 17 - Mask Request 18 - Mask Reply 31 - Conversion Error 32 - Mobile Redirect.")


class _CfgFilterICMPCode_Type(Integer32):
    """Custom type cfgFilterICMPCode based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_CfgFilterICMPCode_Type.__name__ = "Integer32"
_CfgFilterICMPCode_Object = MibTableColumn
cfgFilterICMPCode = _CfgFilterICMPCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 5, 1, 3),
    _CfgFilterICMPCode_Type()
)
cfgFilterICMPCode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterICMPCode.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterICMPCode.setReference("RFC-792 INTERNET CONTROL MESSAGE PROTOCOL")
if mibBuilder.loadTexts:
    cfgFilterICMPCode.setDescription("This object specifies the ICMP message code to be configured in ICMP filter group. Setting this object to '-1' will make the filtering match any ICMP code.")


class _CfgFilterICMPStorageType_Type(StorageType):
    """Custom type cfgFilterICMPStorageType based on StorageType"""
    defaultValue = 3


_CfgFilterICMPStorageType_Type.__name__ = "StorageType"
_CfgFilterICMPStorageType_Object = MibTableColumn
cfgFilterICMPStorageType = _CfgFilterICMPStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 5, 1, 4),
    _CfgFilterICMPStorageType_Type()
)
cfgFilterICMPStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterICMPStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterICMPStorageType.setDescription("The storage type for this conceptual row.")
_CfgFilterICMPGroupRowStatus_Type = RowStatus
_CfgFilterICMPGroupRowStatus_Object = MibTableColumn
cfgFilterICMPGroupRowStatus = _CfgFilterICMPGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 5, 1, 5),
    _CfgFilterICMPGroupRowStatus_Type()
)
cfgFilterICMPGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterICMPGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterICMPGroupRowStatus.setDescription("This object is used for adding/deleting entries in this table. This object can be set to 'active' only with valid value for cfgFilterICMPType object.")
_CfgFilterNestedGroupTable_Object = MibTable
cfgFilterNestedGroupTable = _CfgFilterNestedGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cfgFilterNestedGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNestedGroupTable.setDescription("This table contains lists of filter groups that are configured in other filter group. This table is used for configuring a group as member of another group.")
_CfgFilterNestedGroupEntry_Object = MibTableRow
cfgFilterNestedGroupEntry = _CfgFilterNestedGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 6, 1)
)
cfgFilterNestedGroupEntry.setIndexNames(
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterParentGroupName"),
    (0, "CISCO-FILTER-GROUP-MIB", "cfgFilterNestedGroupName"),
)
if mibBuilder.loadTexts:
    cfgFilterNestedGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNestedGroupEntry.setDescription("An entry in nested filter group table. Each entry contains information on the a group that is configured in another group.")
_CfgFilterParentGroupName_Type = CfgFilterGroupName
_CfgFilterParentGroupName_Object = MibTableColumn
cfgFilterParentGroupName = _CfgFilterParentGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 6, 1, 1),
    _CfgFilterParentGroupName_Type()
)
cfgFilterParentGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfgFilterParentGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterParentGroupName.setDescription("This object identifies the filter group that is previously created and to which another filter group identified by cfgFilterNestedGroupName will be added. The value for this object must correspond to entry in cfgFilterGroupTable.")
_CfgFilterNestedGroupName_Type = CfgFilterGroupName
_CfgFilterNestedGroupName_Object = MibTableColumn
cfgFilterNestedGroupName = _CfgFilterNestedGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 6, 1, 2),
    _CfgFilterNestedGroupName_Type()
)
cfgFilterNestedGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfgFilterNestedGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNestedGroupName.setDescription("This object identifies the filter group that is previously created and is being added to another filter group identified by cfgFilterParentGroupName. The value for this object must correspond to entry in cfgFilterGroupTable. The value for this object should not be same as the value of cfgFilterParentGroupName. The value for this object must be unique amongst the multiple instances with the same value of cfgFilterParentGroupName.")


class _CfgFilterNestedStorageType_Type(StorageType):
    """Custom type cfgFilterNestedStorageType based on StorageType"""
    defaultValue = 3


_CfgFilterNestedStorageType_Type.__name__ = "StorageType"
_CfgFilterNestedStorageType_Object = MibTableColumn
cfgFilterNestedStorageType = _CfgFilterNestedStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 6, 1, 3),
    _CfgFilterNestedStorageType_Type()
)
cfgFilterNestedStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterNestedStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNestedStorageType.setDescription("The storage type for this conceptual row.")
_CfgFilterNestedGroupRowStatus_Type = RowStatus
_CfgFilterNestedGroupRowStatus_Object = MibTableColumn
cfgFilterNestedGroupRowStatus = _CfgFilterNestedGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 1, 6, 1, 4),
    _CfgFilterNestedGroupRowStatus_Type()
)
cfgFilterNestedGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfgFilterNestedGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfgFilterNestedGroupRowStatus.setDescription("This object is used for adding/deleting entries in this table.")
_CiscoFilterGroupMIBConform_ObjectIdentity = ObjectIdentity
ciscoFilterGroupMIBConform = _CiscoFilterGroupMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 2)
)
_CiscoFilterGroupMIBCompl_ObjectIdentity = ObjectIdentity
ciscoFilterGroupMIBCompl = _CiscoFilterGroupMIBCompl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 2, 1)
)
_CiscoFilterGroupMIBGroups_ObjectIdentity = ObjectIdentity
ciscoFilterGroupMIBGroups = _CiscoFilterGroupMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 2, 2)
)

# Managed Objects groups

ciscoFilterObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 2)
)
ciscoFilterObjectGroup.setObjects(
      *(("CISCO-FILTER-GROUP-MIB", "cfgFilterGroupType"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterGroupDescription"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterGroupStorageType"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterGroupRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoFilterObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFilterObjectGroup.setDescription("Configuration parameters for filter groups.")

ciscoFilterNetworkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 3)
)
ciscoFilterNetworkGroup.setObjects(
      *(("CISCO-FILTER-GROUP-MIB", "cfgFilterNetworkAddressType"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterNetworkAddress"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterNetworkMask"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterNetworkStorageType"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterNetworkRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoFilterNetworkGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFilterNetworkGroup.setDescription("Configuration parameters for network filters.")

ciscoFilterIpProtocolGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 4)
)
ciscoFilterIpProtocolGroup.setObjects(
      *(("CISCO-FILTER-GROUP-MIB", "cfgFilterIpProtocolNumber"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterIpProtocolStorageType"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterIpProtocolGroupRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoFilterIpProtocolGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFilterIpProtocolGroup.setDescription("Configuration parameters for protocol filters.")

ciscoFilterIpServiceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 5)
)
ciscoFilterIpServiceGroup.setObjects(
      *(("CISCO-FILTER-GROUP-MIB", "cfgFilterIpServiceType"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterIpServicePortLow"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterIpServicePortHigh"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterIpServiceStorageType"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterIpServiceGroupRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoFilterIpServiceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFilterIpServiceGroup.setDescription("Configuration parameters for port filters.")

ciscoFilterICMPGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 6)
)
ciscoFilterICMPGroup.setObjects(
      *(("CISCO-FILTER-GROUP-MIB", "cfgFilterICMPType"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterICMPCode"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterICMPStorageType"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterICMPGroupRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoFilterICMPGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFilterICMPGroup.setDescription("Configuration parameters related to ICMP filter group.")

ciscoFilterNestedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 1, 7)
)
ciscoFilterNestedGroup.setObjects(
      *(("CISCO-FILTER-GROUP-MIB", "cfgFilterNestedStorageType"),
        ("CISCO-FILTER-GROUP-MIB", "cfgFilterNestedGroupRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoFilterNestedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFilterNestedGroup.setDescription("Configuration parameters related to nesting of filter group.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoFilterGroupConfigMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 474, 2, 1, 1)
)
ciscoFilterGroupConfigMIBCompliance.setObjects(
      *(("CISCO-FILTER-GROUP-MIB", "ciscoFilterObjectGroup"),
        ("CISCO-FILTER-GROUP-MIB", "ciscoFilterNetworkGroup"),
        ("CISCO-FILTER-GROUP-MIB", "ciscoFilterIpProtocolGroup"),
        ("CISCO-FILTER-GROUP-MIB", "ciscoFilterIpServiceGroup"),
        ("CISCO-FILTER-GROUP-MIB", "ciscoFilterICMPGroup"),
        ("CISCO-FILTER-GROUP-MIB", "ciscoFilterNestedGroup"))
)
if mibBuilder.loadTexts:
    ciscoFilterGroupConfigMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFilterGroupConfigMIBCompliance.setDescription("The compliance statement for entities implementing the Cisco IP Protocol Filter MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FILTER-GROUP-MIB",
    **{"CfgFilterGroupName": CfgFilterGroupName,
       "ciscoFilterGroupMIB": ciscoFilterGroupMIB,
       "ciscoFilterGroupMIBNotifs": ciscoFilterGroupMIBNotifs,
       "ciscoFilterGroupMIBObjects": ciscoFilterGroupMIBObjects,
       "cfgFilterConfig": cfgFilterConfig,
       "cfgFilterGroupTable": cfgFilterGroupTable,
       "cfgFilterGroupEntry": cfgFilterGroupEntry,
       "cfgFilterGroupName": cfgFilterGroupName,
       "cfgFilterGroupType": cfgFilterGroupType,
       "cfgFilterGroupDescription": cfgFilterGroupDescription,
       "cfgFilterGroupStorageType": cfgFilterGroupStorageType,
       "cfgFilterGroupRowStatus": cfgFilterGroupRowStatus,
       "cfgFilterNetworkGroupTable": cfgFilterNetworkGroupTable,
       "cfgFilterNetworkGroupEntry": cfgFilterNetworkGroupEntry,
       "cfgFilterNetworkGroupIndex": cfgFilterNetworkGroupIndex,
       "cfgFilterNetworkAddressType": cfgFilterNetworkAddressType,
       "cfgFilterNetworkAddress": cfgFilterNetworkAddress,
       "cfgFilterNetworkMask": cfgFilterNetworkMask,
       "cfgFilterNetworkStorageType": cfgFilterNetworkStorageType,
       "cfgFilterNetworkRowStatus": cfgFilterNetworkRowStatus,
       "cfgFilterIpProtocolGroupTable": cfgFilterIpProtocolGroupTable,
       "cfgFilterIpProtocolGroupEntry": cfgFilterIpProtocolGroupEntry,
       "cfgFilterIpProtocolGroupIndex": cfgFilterIpProtocolGroupIndex,
       "cfgFilterIpProtocolNumber": cfgFilterIpProtocolNumber,
       "cfgFilterIpProtocolStorageType": cfgFilterIpProtocolStorageType,
       "cfgFilterIpProtocolGroupRowStatus": cfgFilterIpProtocolGroupRowStatus,
       "cfgFilterIpServiceGroupTable": cfgFilterIpServiceGroupTable,
       "cfgFilterIpServiceGroupEntry": cfgFilterIpServiceGroupEntry,
       "cfgFilterIpServiceGroupIndex": cfgFilterIpServiceGroupIndex,
       "cfgFilterIpServiceType": cfgFilterIpServiceType,
       "cfgFilterIpServicePortLow": cfgFilterIpServicePortLow,
       "cfgFilterIpServicePortHigh": cfgFilterIpServicePortHigh,
       "cfgFilterIpServiceStorageType": cfgFilterIpServiceStorageType,
       "cfgFilterIpServiceGroupRowStatus": cfgFilterIpServiceGroupRowStatus,
       "cfgFilterICMPGroupTable": cfgFilterICMPGroupTable,
       "cfgFilterICMPGroupEntry": cfgFilterICMPGroupEntry,
       "cfgFilterICMPGroupIndex": cfgFilterICMPGroupIndex,
       "cfgFilterICMPType": cfgFilterICMPType,
       "cfgFilterICMPCode": cfgFilterICMPCode,
       "cfgFilterICMPStorageType": cfgFilterICMPStorageType,
       "cfgFilterICMPGroupRowStatus": cfgFilterICMPGroupRowStatus,
       "cfgFilterNestedGroupTable": cfgFilterNestedGroupTable,
       "cfgFilterNestedGroupEntry": cfgFilterNestedGroupEntry,
       "cfgFilterParentGroupName": cfgFilterParentGroupName,
       "cfgFilterNestedGroupName": cfgFilterNestedGroupName,
       "cfgFilterNestedStorageType": cfgFilterNestedStorageType,
       "cfgFilterNestedGroupRowStatus": cfgFilterNestedGroupRowStatus,
       "ciscoFilterObjectGroup": ciscoFilterObjectGroup,
       "ciscoFilterNetworkGroup": ciscoFilterNetworkGroup,
       "ciscoFilterIpProtocolGroup": ciscoFilterIpProtocolGroup,
       "ciscoFilterIpServiceGroup": ciscoFilterIpServiceGroup,
       "ciscoFilterICMPGroup": ciscoFilterICMPGroup,
       "ciscoFilterNestedGroup": ciscoFilterNestedGroup,
       "ciscoFilterGroupMIBConform": ciscoFilterGroupMIBConform,
       "ciscoFilterGroupMIBCompl": ciscoFilterGroupMIBCompl,
       "ciscoFilterGroupConfigMIBCompliance": ciscoFilterGroupConfigMIBCompliance,
       "ciscoFilterGroupMIBGroups": ciscoFilterGroupMIBGroups}
)
