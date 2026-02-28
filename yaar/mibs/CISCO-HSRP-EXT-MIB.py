# SNMP MIB module (CISCO-HSRP-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-HSRP-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:31:11 2026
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

(cHsrpGrpNumber,) = mibBuilder.importSymbols(
    "CISCO-HSRP-MIB",
    "cHsrpGrpNumber")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoHsrpExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 107)
)
if mibBuilder.loadTexts:
    ciscoHsrpExtMIB.setRevisions(
        ("2010-09-02 00:00",
         "2010-02-05 00:00",
         "2006-02-15 00:00",
         "1998-08-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoHsrpExtMIB.setLastUpdated("201009020000Z")
if mibBuilder.loadTexts:
    ciscoHsrpExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoHsrpExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-hsrp@cisco.com")
if mibBuilder.loadTexts:
    ciscoHsrpExtMIB.setDescription("The Extension MIB module for the CISCO-HSRP-MIB which is based on RFC2281. This MIB provides an extension to the CISCO-HSRP-MIB which defines Cisco's proprietary Hot Standby Routing Protocol (HSRP), defined in RFC2281. The extensions cover assigning of secondary HSRP ip addresses, modifying an HSRP Group's priority by tracking the operational status of interfaces, etc. Terminology: HSRP is a protocol used amoung a group of routers for the purpose of selecting an active router and a standby router. An active router is the router of choice for routing packets. A standby router is a router that takes over the routing duties when an active router fails, or when preset conditions have been met. A HSRP group or a standby group is a set of routers which communicate using HSRP. An HSRP group has a group MAC address and a group IP address. These are the designated addresses. The active router assumes (i.e. inherits) these group addresses. An HSRP group is identified by a ( ifIndex, cHsrpGrpNumber ) pair. BIA stands for Burned In Address.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoHsrpExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoHsrpExtMIBObjects = _CiscoHsrpExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1)
)
_CHsrpExtGroup_ObjectIdentity = ObjectIdentity
cHsrpExtGroup = _CHsrpExtGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1)
)
_CHsrpExtIfTrackedTable_Object = MibTable
cHsrpExtIfTrackedTable = _CHsrpExtIfTrackedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedTable.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedTable.setDescription("A table containing information about tracked interfaces per HSRP group.")
_CHsrpExtIfTrackedEntry_Object = MibTableRow
cHsrpExtIfTrackedEntry = _CHsrpExtIfTrackedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 1, 1)
)
cHsrpExtIfTrackedEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-HSRP-MIB", "cHsrpGrpNumber"),
    (0, "CISCO-HSRP-EXT-MIB", "cHsrpExtIfTracked"),
)
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedEntry.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedEntry.setDescription("Each row of this table allows the tracking of one interface of the HSRP group which is identified by the (ifIndex, cHsrpGrpNumber) values in this table's INDEX clause. Weight(priority) is given to each and every interface tracked. When a tracked interface is unavailable, the HSRP priority of the router is decreased. i.e cHsrpGrpPriority value assigned to an HSRP group will reduce by the value assigned to cHsrpExtIfTrackedPriority. This reduces the likelihood of a router with a failed key interface becoming the active router. Setting cHsrpExtIfTrackedRowStatus to active starts the tracking of cHsrpExtIfTracked by the HSRP group. The value of cHsrpExtIfTrackedRowStatus may be set to destroy at any time. Entries may not be created via SNMP without explicitly setting cHsrpExtIfTrackedRowStatus to either 'createAndGo' or 'createAndWait'. Entries can be created and modified via the management protocol or by the device's local management interface. If the row is not active, and a local management interface command modifies that row, the row may transition to active state. A row entry in the cHsrpExtIfTrackedTable can not be created unless the corresponding row in the cHsrpGrpTable has been created. If that corresponding row in cHsrpGrpTable is deleted, the interfaces it tracks also get deleted. A row which is not in active state will timeout after a configurable period (five minutes by default). This timeout period can be changed by setting cHsrpConfigTimeout.")
_CHsrpExtIfTracked_Type = InterfaceIndex
_CHsrpExtIfTracked_Object = MibTableColumn
cHsrpExtIfTracked = _CHsrpExtIfTracked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 1, 1, 1),
    _CHsrpExtIfTracked_Type()
)
cHsrpExtIfTracked.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cHsrpExtIfTracked.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfTracked.setDescription("The ifIndex value of the tracked interface.")


class _CHsrpExtIfTrackedPriority_Type(Unsigned32):
    """Custom type cHsrpExtIfTrackedPriority based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CHsrpExtIfTrackedPriority_Type.__name__ = "Unsigned32"
_CHsrpExtIfTrackedPriority_Object = MibTableColumn
cHsrpExtIfTrackedPriority = _CHsrpExtIfTrackedPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 1, 1, 2),
    _CHsrpExtIfTrackedPriority_Type()
)
cHsrpExtIfTrackedPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedPriority.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedPriority.setDescription("Priority of the tracked interface for the corresponding { ifIndex, cHsrpGrpNumber } pair. In the range of 0 to 255, 0 is the lowest priority and 255 is the highest. When a tracked interface is unavailable, the cHsrpGrpPriority of the router is decreased by the value of this object instance (If the cHsrpGrpPriority is less than the cHsrpExtIfTrackedPriority, then the HSRP priority becomes 0). This allows a standby router to be configured with a priority such that if the currently active router's priority is lowered because the tracked interface goes down, the standby router can takeover.")
_CHsrpExtIfTrackedRowStatus_Type = RowStatus
_CHsrpExtIfTrackedRowStatus_Object = MibTableColumn
cHsrpExtIfTrackedRowStatus = _CHsrpExtIfTrackedRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 1, 1, 3),
    _CHsrpExtIfTrackedRowStatus_Type()
)
cHsrpExtIfTrackedRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedRowStatus.setDescription("The control that allows modification, creation, and deletion of entries. For detailed rules see the DESCRIPTION for cHsrpExtIfTrackedEntry.")


class _CHsrpExtIfTrackedIpNone_Type(TruthValue):
    """Custom type cHsrpExtIfTrackedIpNone based on TruthValue"""
    defaultValue = 2


_CHsrpExtIfTrackedIpNone_Type.__name__ = "TruthValue"
_CHsrpExtIfTrackedIpNone_Object = MibTableColumn
cHsrpExtIfTrackedIpNone = _CHsrpExtIfTrackedIpNone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 1, 1, 4),
    _CHsrpExtIfTrackedIpNone_Type()
)
cHsrpExtIfTrackedIpNone.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedIpNone.setStatus("deprecated")
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedIpNone.setDescription("This object specifies the disable HSRP IPv4 virtual IP address.")
_CHsrpExtSecAddrTable_Object = MibTable
cHsrpExtSecAddrTable = _CHsrpExtSecAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cHsrpExtSecAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtSecAddrTable.setDescription("A table containing information about secondary HSRP IP Addresses per interface and group.")
_CHsrpExtSecAddrEntry_Object = MibTableRow
cHsrpExtSecAddrEntry = _CHsrpExtSecAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 2, 1)
)
cHsrpExtSecAddrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-HSRP-MIB", "cHsrpGrpNumber"),
    (0, "CISCO-HSRP-EXT-MIB", "cHsrpExtSecAddrAddress"),
)
if mibBuilder.loadTexts:
    cHsrpExtSecAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtSecAddrEntry.setDescription("The CHsrpExtSecAddrEntry allows creation of secondary IP Addresses for each cHsrpGrpEntry row. Secondary addresses can be added by setting cHsrpExtSecAddrRowStatus to be active. The value of cHsrpExtSecAddrRowStatus may be set to destroy at any time. Entries may not be created via SNMP without explicitly setting cHsrpExtSecAddrRowStatus to either 'createAndGo' or 'createAndWait'. Entries can be created and modified via the management protocol or by the device's local management interface. If the row is not active, and a local management interface command modifies that row, the row may transition to active state. A row which is not in active state will timeout after a configurable period (five minutes by default). This timeout period can be changed by setting cHsrpConfigTimeout. Before creation of a cHsrpExtSecAddrEntry row, either cHsrpGrpConfiguredVirtualIpAddr or cHsrpGrpLearnedVirtualIpAddr must have a valid IP Address. This is because a secondary ip address cannot be created unless the primary ip address has already been set. To create a new cHsrpExtSecAddrEntry row, a management station should choose the ifIndex of the interface which is to be added as part of an HSRP group. Also, an HSRP group number and a cHsrpExtSecAddrAddress should be chosen. Deleting a {ifIndex, cHsrpGrpNumber} row in the cHsrpGrpTable will delete all corresponding rows in the cHsrpExtSecAddrTable. Deleting a primary address value in the cHsrpGrpEntry row will delete all secondary addresses for the same {ifIndex, cHsrpGrpNumber} pair.")
_CHsrpExtSecAddrAddress_Type = IpAddress
_CHsrpExtSecAddrAddress_Object = MibTableColumn
cHsrpExtSecAddrAddress = _CHsrpExtSecAddrAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 2, 1, 1),
    _CHsrpExtSecAddrAddress_Type()
)
cHsrpExtSecAddrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cHsrpExtSecAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtSecAddrAddress.setDescription("A secondary IpAddress for the {ifIndex, cHsrpGrpNumber} pair. As explained in the DESCRIPTION for cHsrpExtSecAddrEntry, a primary address must exist before a secondary address for the same {ifIndex, cHsrpGrpNumber} pair can be created.")
_CHsrpExtSecAddrRowStatus_Type = RowStatus
_CHsrpExtSecAddrRowStatus_Object = MibTableColumn
cHsrpExtSecAddrRowStatus = _CHsrpExtSecAddrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 2, 1, 2),
    _CHsrpExtSecAddrRowStatus_Type()
)
cHsrpExtSecAddrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtSecAddrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtSecAddrRowStatus.setDescription("The control that allows modification, creation, and deletion of entries. For detailed rules see the DESCRIPTION for cHsrpExtSecAddrEntry.")
_CHsrpExtIfStandbyTable_Object = MibTable
cHsrpExtIfStandbyTable = _CHsrpExtIfStandbyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyTable.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyTable.setDescription("A table containing information about standby interfaces per HSRP group.")
_CHsrpExtIfStandbyEntry_Object = MibTableRow
cHsrpExtIfStandbyEntry = _CHsrpExtIfStandbyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 3, 1)
)
cHsrpExtIfStandbyEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-HSRP-MIB", "cHsrpGrpNumber"),
    (0, "CISCO-HSRP-EXT-MIB", "cHsrpExtIfStandbyIndex"),
)
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyEntry.setDescription("The cHsrpExtIfStandbyEntry allows an HSRP group interface to track one or more standby interfaces. To create a new cHsrpExtIfStandbyEntry row, a management station should choose the ifIndex of the interface which is to be added as part of an HSRP group. Also, an HSRP group number and a cHsrpExtIfStandbyIndex should be chosen.")


class _CHsrpExtIfStandbyIndex_Type(Unsigned32):
    """Custom type cHsrpExtIfStandbyIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4),
    )


_CHsrpExtIfStandbyIndex_Type.__name__ = "Unsigned32"
_CHsrpExtIfStandbyIndex_Object = MibTableColumn
cHsrpExtIfStandbyIndex = _CHsrpExtIfStandbyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 3, 1, 1),
    _CHsrpExtIfStandbyIndex_Type()
)
cHsrpExtIfStandbyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyIndex.setDescription("This object defines the index of the standby table.")
_CHsrpExtIfStandbyDestAddrType_Type = InetAddressType
_CHsrpExtIfStandbyDestAddrType_Object = MibTableColumn
cHsrpExtIfStandbyDestAddrType = _CHsrpExtIfStandbyDestAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 3, 1, 2),
    _CHsrpExtIfStandbyDestAddrType_Type()
)
cHsrpExtIfStandbyDestAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyDestAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyDestAddrType.setDescription("This object specifies the type of Internet address denoted by cHsrpExtIfStandbyDestAddr.")
_CHsrpExtIfStandbyDestAddr_Type = InetAddress
_CHsrpExtIfStandbyDestAddr_Object = MibTableColumn
cHsrpExtIfStandbyDestAddr = _CHsrpExtIfStandbyDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 3, 1, 3),
    _CHsrpExtIfStandbyDestAddr_Type()
)
cHsrpExtIfStandbyDestAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyDestAddr.setDescription("This object specifies the destination IP address of the standby router.")
_CHsrpExtIfStandbySourceAddrType_Type = InetAddressType
_CHsrpExtIfStandbySourceAddrType_Object = MibTableColumn
cHsrpExtIfStandbySourceAddrType = _CHsrpExtIfStandbySourceAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 3, 1, 4),
    _CHsrpExtIfStandbySourceAddrType_Type()
)
cHsrpExtIfStandbySourceAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbySourceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbySourceAddrType.setDescription("This object specifies the type of Internet address denoted by cHsrpExtIfStandbySourceAddr.")
_CHsrpExtIfStandbySourceAddr_Type = InetAddress
_CHsrpExtIfStandbySourceAddr_Object = MibTableColumn
cHsrpExtIfStandbySourceAddr = _CHsrpExtIfStandbySourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 3, 1, 5),
    _CHsrpExtIfStandbySourceAddr_Type()
)
cHsrpExtIfStandbySourceAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbySourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbySourceAddr.setDescription("This object specifies the source IP address of the standby router.")
_CHsrpExtIfStandbyRowStatus_Type = RowStatus
_CHsrpExtIfStandbyRowStatus_Object = MibTableColumn
cHsrpExtIfStandbyRowStatus = _CHsrpExtIfStandbyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 1, 3, 1, 6),
    _CHsrpExtIfStandbyRowStatus_Type()
)
cHsrpExtIfStandbyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyRowStatus.setDescription("The control that allows modification, creation, and deletion of entries. Entries may not be created via SNMP without explicitly setting cHsrpExtIfStandbyRowStatus to either 'createAndGo' or 'createAndWait'.")
_CHsrpExtIfBIA_ObjectIdentity = ObjectIdentity
cHsrpExtIfBIA = _CHsrpExtIfBIA_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 2)
)
_CHsrpExtIfTable_Object = MibTable
cHsrpExtIfTable = _CHsrpExtIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cHsrpExtIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfTable.setDescription("HSRP-specific configurations for each physical interface.")
_CHsrpExtIfEntry_Object = MibTableRow
cHsrpExtIfEntry = _CHsrpExtIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 2, 1, 1)
)
cHsrpExtIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cHsrpExtIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfEntry.setDescription("If HSRP entries on this interface must use the BIA (Burned In Address), there must be an entry for the interface in this table. Entries of this table are only accessible if HSRP has been enabled i.e entries can not be created if HSRP is not enabled. Also, the interfaces should be of IEEE 802 ones (Ethernet, Token Ring, FDDI,VLAN, LANE, TR-LANE). Setting cHsrpExtIfRowStatus to active initiates the entry with default value for cHsrpExtIfUseBIA as FALSE. The value of cHsrpExtIfRowStatus may be set to destroy at any time. If the row is not initiated, it is similar to having cHsrpExtIfUseBIA as FALSE. Entries may not be created via SNMP without explicitly setting cHsrpExtIfRowStatus to either 'createAndGo' or 'createAndWait'. Entries can be created and modified via the management protocol or by the device's local management interface. If the row is not active, and a local management interface command modifies that row, the row may transition to active state. A row which is not in active state will timeout after a configurable period (five minutes by default). This timeout period can be changed by setting cHsrpConfigTimeout.")


class _CHsrpExtIfUseBIA_Type(TruthValue):
    """Custom type cHsrpExtIfUseBIA based on TruthValue"""
    defaultValue = 2


_CHsrpExtIfUseBIA_Type.__name__ = "TruthValue"
_CHsrpExtIfUseBIA_Object = MibTableColumn
cHsrpExtIfUseBIA = _CHsrpExtIfUseBIA_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 2, 1, 1, 1),
    _CHsrpExtIfUseBIA_Type()
)
cHsrpExtIfUseBIA.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtIfUseBIA.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfUseBIA.setDescription("If set to TRUE, the HSRP Group MAC Address for all groups on this interface will be the burned-in-address. Otherwise, this will be determined by ciscoHsrpGroupNumber. In case of sub-interfaces, UseBIA applies to all sub-interfaces on an interface and to all groups on those sub-interfaces.")
_CHsrpExtIfRowStatus_Type = RowStatus
_CHsrpExtIfRowStatus_Object = MibTableColumn
cHsrpExtIfRowStatus = _CHsrpExtIfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 1, 2, 1, 1, 2),
    _CHsrpExtIfRowStatus_Type()
)
cHsrpExtIfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpExtIfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfRowStatus.setDescription("The control that allows modification, creation, and deletion of entries. For detailed rules see the DESCRIPTION for cHsrpExtIfEntry.")
_CHsrpExtConformance_ObjectIdentity = ObjectIdentity
cHsrpExtConformance = _CHsrpExtConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3)
)
_CHsrpExtCompliances_ObjectIdentity = ObjectIdentity
cHsrpExtCompliances = _CHsrpExtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3, 1)
)
_CHsrpExtComplianceGroups_ObjectIdentity = ObjectIdentity
cHsrpExtComplianceGroups = _CHsrpExtComplianceGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3, 2)
)

# Managed Objects groups

cHsrpExtIfTrackedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3, 2, 1)
)
cHsrpExtIfTrackedGroup.setObjects(
      *(("CISCO-HSRP-EXT-MIB", "cHsrpExtIfTrackedPriority"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfTrackedRowStatus"))
)
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedGroup.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedGroup.setDescription("The collection of objects used to add, delete and retrieve the interfaces getting tracked for HSRP groups.")

cHsrpExtSecAddrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3, 2, 2)
)
cHsrpExtSecAddrGroup.setObjects(
    ("CISCO-HSRP-EXT-MIB", "cHsrpExtSecAddrRowStatus")
)
if mibBuilder.loadTexts:
    cHsrpExtSecAddrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtSecAddrGroup.setDescription("The collection of objects used to add, delete and retrieve primary and secondary Ip Addresses for HSRP groups.")

cHsrpExtIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3, 2, 3)
)
cHsrpExtIfGroup.setObjects(
      *(("CISCO-HSRP-EXT-MIB", "cHsrpExtIfUseBIA"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfRowStatus"))
)
if mibBuilder.loadTexts:
    cHsrpExtIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfGroup.setDescription("Object which tells if HSRP entries on this interface must use BIA or not.")

cHsrpExtIfStandbyGroup91 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3, 2, 4)
)
cHsrpExtIfStandbyGroup91.setObjects(
      *(("CISCO-HSRP-EXT-MIB", "cHsrpExtIfStandbyDestAddrType"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfStandbyDestAddr"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfStandbySourceAddrType"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfStandbySourceAddr"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfStandbyRowStatus"))
)
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyGroup91.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpExtIfStandbyGroup91.setDescription("The collection of objects used to add, delete and retrieve the interfaces getting standby for HSRP groups.")

cHsrpExtIfTrackedGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3, 2, 5)
)
cHsrpExtIfTrackedGroupSup1.setObjects(
    ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfTrackedIpNone")
)
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedGroupSup1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cHsrpExtIfTrackedGroupSup1.setDescription("The collection of HSRP interface tracked objects which suppliments cHsrpExtIfTrackedGroup.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cHsrpExtCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3, 1, 1)
)
cHsrpExtCompliance.setObjects(
      *(("CISCO-HSRP-EXT-MIB", "cHsrpExtIfTrackedGroup"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtSecAddrGroup"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfGroup"))
)
if mibBuilder.loadTexts:
    cHsrpExtCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cHsrpExtCompliance.setDescription("The compliance statement for entities which implement the CISCO-HSRP-EXT-MIB. This is deprecated by cHsrpExtComplianceRev1.")

cHsrpExtComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3, 1, 2)
)
cHsrpExtComplianceRev1.setObjects(
      *(("CISCO-HSRP-EXT-MIB", "cHsrpExtIfTrackedGroup"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtSecAddrGroup"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfGroup"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfStandbyGroup91"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfTrackedGroupSup1"))
)
if mibBuilder.loadTexts:
    cHsrpExtComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cHsrpExtComplianceRev1.setDescription("the compliance statement for entities which implement the CISCO-HSRP-EXT-MIB.This is deprecated by cHsrpExtComplianceRev2.")

cHsrpExtComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 107, 3, 1, 3)
)
cHsrpExtComplianceRev2.setObjects(
      *(("CISCO-HSRP-EXT-MIB", "cHsrpExtIfTrackedGroup"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtSecAddrGroup"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfGroup"),
        ("CISCO-HSRP-EXT-MIB", "cHsrpExtIfStandbyGroup91"))
)
if mibBuilder.loadTexts:
    cHsrpExtComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cHsrpExtComplianceRev2.setDescription("the compliance statement for entities which implement the CISCO-HSRP-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-HSRP-EXT-MIB",
    **{"ciscoHsrpExtMIB": ciscoHsrpExtMIB,
       "ciscoHsrpExtMIBObjects": ciscoHsrpExtMIBObjects,
       "cHsrpExtGroup": cHsrpExtGroup,
       "cHsrpExtIfTrackedTable": cHsrpExtIfTrackedTable,
       "cHsrpExtIfTrackedEntry": cHsrpExtIfTrackedEntry,
       "cHsrpExtIfTracked": cHsrpExtIfTracked,
       "cHsrpExtIfTrackedPriority": cHsrpExtIfTrackedPriority,
       "cHsrpExtIfTrackedRowStatus": cHsrpExtIfTrackedRowStatus,
       "cHsrpExtIfTrackedIpNone": cHsrpExtIfTrackedIpNone,
       "cHsrpExtSecAddrTable": cHsrpExtSecAddrTable,
       "cHsrpExtSecAddrEntry": cHsrpExtSecAddrEntry,
       "cHsrpExtSecAddrAddress": cHsrpExtSecAddrAddress,
       "cHsrpExtSecAddrRowStatus": cHsrpExtSecAddrRowStatus,
       "cHsrpExtIfStandbyTable": cHsrpExtIfStandbyTable,
       "cHsrpExtIfStandbyEntry": cHsrpExtIfStandbyEntry,
       "cHsrpExtIfStandbyIndex": cHsrpExtIfStandbyIndex,
       "cHsrpExtIfStandbyDestAddrType": cHsrpExtIfStandbyDestAddrType,
       "cHsrpExtIfStandbyDestAddr": cHsrpExtIfStandbyDestAddr,
       "cHsrpExtIfStandbySourceAddrType": cHsrpExtIfStandbySourceAddrType,
       "cHsrpExtIfStandbySourceAddr": cHsrpExtIfStandbySourceAddr,
       "cHsrpExtIfStandbyRowStatus": cHsrpExtIfStandbyRowStatus,
       "cHsrpExtIfBIA": cHsrpExtIfBIA,
       "cHsrpExtIfTable": cHsrpExtIfTable,
       "cHsrpExtIfEntry": cHsrpExtIfEntry,
       "cHsrpExtIfUseBIA": cHsrpExtIfUseBIA,
       "cHsrpExtIfRowStatus": cHsrpExtIfRowStatus,
       "cHsrpExtConformance": cHsrpExtConformance,
       "cHsrpExtCompliances": cHsrpExtCompliances,
       "cHsrpExtCompliance": cHsrpExtCompliance,
       "cHsrpExtComplianceRev1": cHsrpExtComplianceRev1,
       "cHsrpExtComplianceRev2": cHsrpExtComplianceRev2,
       "cHsrpExtComplianceGroups": cHsrpExtComplianceGroups,
       "cHsrpExtIfTrackedGroup": cHsrpExtIfTrackedGroup,
       "cHsrpExtSecAddrGroup": cHsrpExtSecAddrGroup,
       "cHsrpExtIfGroup": cHsrpExtIfGroup,
       "cHsrpExtIfStandbyGroup91": cHsrpExtIfStandbyGroup91,
       "cHsrpExtIfTrackedGroupSup1": cHsrpExtIfTrackedGroupSup1}
)
