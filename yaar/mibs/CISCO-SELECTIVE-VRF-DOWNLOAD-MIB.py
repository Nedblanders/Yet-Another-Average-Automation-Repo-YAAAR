# SNMP MIB module (CISCO-SELECTIVE-VRF-DOWNLOAD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SELECTIVE-VRF-DOWNLOAD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:38 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(AddressFamilyNumbers,) = mibBuilder.importSymbols(
    "IANA-ADDRESS-FAMILY-NUMBERS-MIB",
    "AddressFamilyNumbers")

(MplsL3VpnName,) = mibBuilder.importSymbols(
    "MPLS-L3VPN-STD-MIB",
    "MplsL3VpnName")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoSelectiveVrfDownloadMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 775)
)
if mibBuilder.loadTexts:
    ciscoSelectiveVrfDownloadMIB.setRevisions(
        ("2011-06-22 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSelectiveVrfDownloadMIB.setLastUpdated("201106220000Z")
if mibBuilder.loadTexts:
    ciscoSelectiveVrfDownloadMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSelectiveVrfDownloadMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSelectiveVrfDownloadMIB.setDescription("This MIB module defines objects describing selective VRF download. The selective VRF download feature makes a best effort to download only those prefixes and labels to a physical entity required to forward traffic through the physical entity. The feature accomplishes this by characterizing roles for physical entities baed on their configuration. Following terminology is introduced with selective VRF download feature: Core Facing A physical entity which has only core facing interfaces (interfaces that connect to other Provider/Provider Edge devices). Customer Facing A line physical entity which has one or more customer facing interfaces (interfaces that connect to Customer Edge devices in different VRFs). Local prefix A prefix that is received from a Customer edge device connected to the router in a configured VRF context. Remote prefix A prefix received from another Provider Edge device and is imported to a configured VRF. See the following references for futher information: RFC 3813 - Multiprotocol Label Switching (MPLS) Label Switching Router (LSR) Management Information base (MIB), C. Srinivasan, A. Vishwanathan, and T. Nadeau, June 2004 RFC 4382 - MPLS/BGP Layer 3 Virtual Private Network (VPN) Management Information Base, T. Nadeau & van Der Linde, February 2006 Acronyms: VRF Virtual Routing and Forwarding VPN Virtual Private Network P Provider Core Device PE Provider Edge Device CE Customer Edge Device AFI Address Family Identifier CEF Cisco Express Forwarding")


# Types definitions


# TEXTUAL-CONVENTIONS



class SVDEntityRole(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("invalid", 1),
          ("standard", 2),
          ("core", 3),
          ("customer", 4),
          ("noInterest", 5),
          ("vpnOnlyCustomer", 6))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes the role of a physical entity with respect to selective VRF download feature. 'invalid': The role of the physical entity is unknown, unconfigured, or the selective VRF download feature has yet to calculate it. 'standard': The role of the physical entity has interfaces configured in the default table and other VRF tables. The selective VRF download feature downloads all VRFs and prefixes to the physical entity. 'core': The role of the physical entity only has interfaces configured in the default table. The selective VRF download feature downloads all VRFs and local customer prefixes to the physical entity. 'customer': The role of the physical entity only has interfaces configured in VRF tables other than the default. The selective VRF download feature downloads all prefixes for locally provisioned VRFs. 'noInterest': The role of the physical entity does not have interfaces configured in any VRF tables. The selective VRF download feature does not download any prefixes to the physical entity. 'vpnOnlyCustomer': The role of the physical entity is for VPN-only customers (i.e., customers that do not need access to global routes). The selective VRF download feature downloads provisioned VRFs to the physical entity, and it filters all BGP routes from the default table."


# MIB Managed Objects in the order of their OIDs

_CiscoSelectiveVrfDownloadMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSelectiveVrfDownloadMIBNotifs = _CiscoSelectiveVrfDownloadMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 0)
)
_CiscoSelectiveVrfDownloadMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSelectiveVrfDownloadMIBObjects = _CiscoSelectiveVrfDownloadMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1)
)


class _CsvdAdminEnable_Type(TruthValue):
    """Custom type csvdAdminEnable based on TruthValue"""
    defaultValue = 1


_CsvdAdminEnable_Type.__name__ = "TruthValue"
_CsvdAdminEnable_Object = MibScalar
csvdAdminEnable = _CsvdAdminEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 1),
    _CsvdAdminEnable_Type()
)
csvdAdminEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csvdAdminEnable.setStatus("current")
if mibBuilder.loadTexts:
    csvdAdminEnable.setDescription("This object specifies the desired state of selective VRF download feature. When a managed system initializes, it starts with csvdAdminEnable in the true(1) state. As a result of either explicit management action or per configuration information retained by the managed system, csvdAdminEnable is then changed to false(2) state (or remains in the true(1) state.")
_CsvdOperEnable_Type = TruthValue
_CsvdOperEnable_Object = MibScalar
csvdOperEnable = _CsvdOperEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 2),
    _CsvdOperEnable_Type()
)
csvdOperEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdOperEnable.setStatus("current")
if mibBuilder.loadTexts:
    csvdOperEnable.setDescription("This object indicates the current operational state of selective VRF download feature. If csvdAdminEnable is changed then csvdOperEnable should change to the same value after the external action is triggered. As an external action implementations may require router reload or switchover of the route-processor for the change to take effect.")


class _CsvdEntityRoleChangeNotificationEnable_Type(TruthValue):
    """Custom type csvdEntityRoleChangeNotificationEnable based on TruthValue"""
    defaultValue = 1


_CsvdEntityRoleChangeNotificationEnable_Type.__name__ = "TruthValue"
_CsvdEntityRoleChangeNotificationEnable_Object = MibScalar
csvdEntityRoleChangeNotificationEnable = _CsvdEntityRoleChangeNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 3),
    _CsvdEntityRoleChangeNotificationEnable_Type()
)
csvdEntityRoleChangeNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csvdEntityRoleChangeNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    csvdEntityRoleChangeNotificationEnable.setDescription("This object specifies whether the system generates the csvdEntityRoleChangeNotification.")
_CsvdCounterDiscontinuityTime_Type = TimeStamp
_CsvdCounterDiscontinuityTime_Object = MibScalar
csvdCounterDiscontinuityTime = _CsvdCounterDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 4),
    _CsvdCounterDiscontinuityTime_Type()
)
csvdCounterDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdCounterDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    csvdCounterDiscontinuityTime.setDescription("This object indicates the value of sysUpTime on the most recent occasion at which selective VRF download counters suffered a discontinuity. The relevant counters are the instances of any Counter32 objects contained in csvdStateTable. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CsvdStateTable_Object = MibTable
csvdStateTable = _CsvdStateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 5)
)
if mibBuilder.loadTexts:
    csvdStateTable.setStatus("current")
if mibBuilder.loadTexts:
    csvdStateTable.setDescription("This table lists the state relating to the selective VRF download feature for each physical entity capable of forwarding packets. This table has an expansion dependent relationship on the entPhysicalTable, containing zero or more rows each row in the entPhysicalEntity. If the physical entity is capable of forwarding packets, it contains a row for each address family it supports.")
_CsvdStateEntry_Object = MibTableRow
csvdStateEntry = _CsvdStateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 5, 1)
)
csvdStateEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdStateAFI"),
)
if mibBuilder.loadTexts:
    csvdStateEntry.setStatus("current")
if mibBuilder.loadTexts:
    csvdStateEntry.setDescription("An entry describes state relating to the selective VRF download feature. The system creates an entry each for each supported AFI when a new physical entity capable of forwarding packets becomes operational. The system destroys all the entries associated with the physical entity when it goes away.")
_CsvdStateAFI_Type = AddressFamilyNumbers
_CsvdStateAFI_Object = MibTableColumn
csvdStateAFI = _CsvdStateAFI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 5, 1, 1),
    _CsvdStateAFI_Type()
)
csvdStateAFI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csvdStateAFI.setStatus("current")
if mibBuilder.loadTexts:
    csvdStateAFI.setDescription("This object indicates the AFI for which the row pertains.")
_CsvdStateEntityRole_Type = SVDEntityRole
_CsvdStateEntityRole_Object = MibTableColumn
csvdStateEntityRole = _CsvdStateEntityRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 5, 1, 2),
    _CsvdStateEntityRole_Type()
)
csvdStateEntityRole.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csvdStateEntityRole.setStatus("current")
if mibBuilder.loadTexts:
    csvdStateEntityRole.setDescription("This object specifies the selective VRF download role of the physical entity. It can be updated based on interface to VRF association change or ip-address assignment to an interface belonging to the physical entity. For example:- - if no interfaces on a physical entity have IPv4 address configured, then it would be in Customer Facing Role for IPv4 address family. - if no interfaces on a physical entity have IPv6 address configured, then it would be in Not Interested Role for IPv6 address family. - now if the user adds an IPv4 address to an interface in default VRF, then the physical entity would turn Core-Facing for IPv4 AFI. - if the user would have added this interface in a named VRF, then the physical entity would have remained in Customer-Facing for IPv4 AFI. - if there are interfaces configured in both default VRF and named VRFs then the physical entity would turn in to Standard Role.")
_CsvdStateEntityRoleLastChange_Type = TimeStamp
_CsvdStateEntityRoleLastChange_Object = MibTableColumn
csvdStateEntityRoleLastChange = _CsvdStateEntityRoleLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 5, 1, 3),
    _CsvdStateEntityRoleLastChange_Type()
)
csvdStateEntityRoleLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdStateEntityRoleLastChange.setStatus("current")
if mibBuilder.loadTexts:
    csvdStateEntityRoleLastChange.setDescription("This object indicates the value of sysUpTime the last time the corresponding instance of csvdStateEntityRole changed.")
_CsvdStateEntityRoleTransitions_Type = Counter32
_CsvdStateEntityRoleTransitions_Object = MibTableColumn
csvdStateEntityRoleTransitions = _CsvdStateEntityRoleTransitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 5, 1, 4),
    _CsvdStateEntityRoleTransitions_Type()
)
csvdStateEntityRoleTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdStateEntityRoleTransitions.setStatus("current")
if mibBuilder.loadTexts:
    csvdStateEntityRoleTransitions.setDescription("This object indicates the number of times the corresponding instance of csvdStateEntityRole has changed. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the corresponding instance of csvdCounterDiscontinuityTime.")
_CsvdRoleHistory_ObjectIdentity = ObjectIdentity
csvdRoleHistory = _CsvdRoleHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 6)
)


class _CsvdRoleHistorySize_Type(Unsigned32):
    """Custom type csvdRoleHistorySize based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CsvdRoleHistorySize_Type.__name__ = "Unsigned32"
_CsvdRoleHistorySize_Object = MibScalar
csvdRoleHistorySize = _CsvdRoleHistorySize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 6, 1),
    _CsvdRoleHistorySize_Type()
)
csvdRoleHistorySize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csvdRoleHistorySize.setStatus("current")
if mibBuilder.loadTexts:
    csvdRoleHistorySize.setDescription("This object specifies the maximum number of rows the csvdRoleHistoryTable can contain at any given time. If the role changes and the csvdRoleHistoryTable already contains a number of rows equal to the value of this object, then it destroys the oldest row before creating a new one.")


class _CsvdRoleHistoryLastIndex_Type(Unsigned32):
    """Custom type csvdRoleHistoryLastIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CsvdRoleHistoryLastIndex_Type.__name__ = "Unsigned32"
_CsvdRoleHistoryLastIndex_Object = MibScalar
csvdRoleHistoryLastIndex = _CsvdRoleHistoryLastIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 6, 2),
    _CsvdRoleHistoryLastIndex_Type()
)
csvdRoleHistoryLastIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdRoleHistoryLastIndex.setStatus("current")
if mibBuilder.loadTexts:
    csvdRoleHistoryLastIndex.setDescription("This object indicates the value of csvdRoleHistoryIndex corresponding to the last row created in the csvdRoleHistoryTable.")
_CsvdRoleHistoryTable_Object = MibTable
csvdRoleHistoryTable = _CsvdRoleHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 6, 3)
)
if mibBuilder.loadTexts:
    csvdRoleHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    csvdRoleHistoryTable.setDescription("This table lists the role change history per address family (ipv4 and ipv6) for each physical entity capable of forwarding packets. This table has an expansion dependant relationship on csvdStateTable, containing zero or more rows for each row in csvdStateTable.")
_CsvdRoleHistoryEntry_Object = MibTableRow
csvdRoleHistoryEntry = _CsvdRoleHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 6, 3, 1)
)
csvdRoleHistoryEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdStateAFI"),
    (0, "CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdRoleHistoryIndex"),
)
if mibBuilder.loadTexts:
    csvdRoleHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    csvdRoleHistoryEntry.setDescription("An entry describes a change in the role of a physical entity.")


class _CsvdRoleHistoryIndex_Type(Unsigned32):
    """Custom type csvdRoleHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CsvdRoleHistoryIndex_Type.__name__ = "Unsigned32"
_CsvdRoleHistoryIndex_Object = MibTableColumn
csvdRoleHistoryIndex = _CsvdRoleHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 6, 3, 1, 1),
    _CsvdRoleHistoryIndex_Type()
)
csvdRoleHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csvdRoleHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    csvdRoleHistoryIndex.setDescription("This object indicates an arbitrary integer-value uniquely identifying the entry.")
_CsvdRoleHistoryRole_Type = SVDEntityRole
_CsvdRoleHistoryRole_Object = MibTableColumn
csvdRoleHistoryRole = _CsvdRoleHistoryRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 6, 3, 1, 2),
    _CsvdRoleHistoryRole_Type()
)
csvdRoleHistoryRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdRoleHistoryRole.setStatus("current")
if mibBuilder.loadTexts:
    csvdRoleHistoryRole.setDescription("This object indicates the selective VRF download role for a given history index.")
_CsvdRoleHistoryRoleChangeTime_Type = TimeStamp
_CsvdRoleHistoryRoleChangeTime_Object = MibTableColumn
csvdRoleHistoryRoleChangeTime = _CsvdRoleHistoryRoleChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 6, 3, 1, 3),
    _CsvdRoleHistoryRoleChangeTime_Type()
)
csvdRoleHistoryRoleChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdRoleHistoryRoleChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    csvdRoleHistoryRoleChangeTime.setDescription("This object indicates the value of sysUpTime when entry was created.")
_CsvdVrfTable_Object = MibTable
csvdVrfTable = _CsvdVrfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 7)
)
if mibBuilder.loadTexts:
    csvdVrfTable.setStatus("current")
if mibBuilder.loadTexts:
    csvdVrfTable.setDescription("This table lists VRF tables selectively downloaded to each physical entity capable of forwarding packets. This table has an expansion dependent relationship on the csvdStateTable, containing zero or more rows for each address family supported by each physical entity capable of forwarding packets.")
_CsvdVrfEntry_Object = MibTableRow
csvdVrfEntry = _CsvdVrfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 7, 1)
)
csvdVrfEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdStateAFI"),
    (0, "CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdVrfName"),
)
if mibBuilder.loadTexts:
    csvdVrfEntry.setStatus("current")
if mibBuilder.loadTexts:
    csvdVrfEntry.setDescription("An entry describes a VRF selectively downloaded to a physical entity capable of forwarding packets. The system creates an entry when the selective VRF download feature determines that a physical entity requires a VRF. The system destroys an entry when the selective VRF download feature determines that a physical entity does not require a VRF.")
_CsvdVrfName_Type = MplsL3VpnName
_CsvdVrfName_Object = MibTableColumn
csvdVrfName = _CsvdVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 7, 1, 1),
    _CsvdVrfName_Type()
)
csvdVrfName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csvdVrfName.setStatus("current")
if mibBuilder.loadTexts:
    csvdVrfName.setReference("T. Nadeau and H. van der Linde, 'MPLS/BGP Layer 3 Virtual Private Network (VPN) Management Information Base', RFC-4382, February 2006.")
if mibBuilder.loadTexts:
    csvdVrfName.setDescription("This object indicates the name of the VRF.")
_CsvdPrefixCount_Type = Gauge32
_CsvdPrefixCount_Object = MibTableColumn
csvdPrefixCount = _CsvdPrefixCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 7, 1, 2),
    _CsvdPrefixCount_Type()
)
csvdPrefixCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdPrefixCount.setStatus("current")
if mibBuilder.loadTexts:
    csvdPrefixCount.setDescription("This object indicates the total number of prefixes downloaded from the VRF table. The value of this object may not equal to the sum of the values of the corresponding instance of csvdLocalPrefixCount and csvdRemotePrefixCount, as the VRF table may have special internal prefixes to support the CEF implementation.")
_CsvdLocalPrefixCount_Type = Gauge32
_CsvdLocalPrefixCount_Object = MibTableColumn
csvdLocalPrefixCount = _CsvdLocalPrefixCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 7, 1, 3),
    _CsvdLocalPrefixCount_Type()
)
csvdLocalPrefixCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdLocalPrefixCount.setStatus("current")
if mibBuilder.loadTexts:
    csvdLocalPrefixCount.setDescription("This object indicates the number of local prefixes downloaded from the VRF table.")
_CsvdRemotePrefixCount_Type = Gauge32
_CsvdRemotePrefixCount_Object = MibTableColumn
csvdRemotePrefixCount = _CsvdRemotePrefixCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 7, 1, 4),
    _CsvdRemotePrefixCount_Type()
)
csvdRemotePrefixCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdRemotePrefixCount.setStatus("current")
if mibBuilder.loadTexts:
    csvdRemotePrefixCount.setDescription("This object indicates the number of remote prefixes downloaded from the VRF table.")


class _CsvdTableConvergedFlag_Type(TruthValue):
    """Custom type csvdTableConvergedFlag based on TruthValue"""
    defaultValue = 2


_CsvdTableConvergedFlag_Type.__name__ = "TruthValue"
_CsvdTableConvergedFlag_Object = MibTableColumn
csvdTableConvergedFlag = _CsvdTableConvergedFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 1, 7, 1, 5),
    _CsvdTableConvergedFlag_Type()
)
csvdTableConvergedFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csvdTableConvergedFlag.setStatus("current")
if mibBuilder.loadTexts:
    csvdTableConvergedFlag.setDescription("This object indicates whether the VRF table has converged. Once all the prefixes for the VRF table have been updated and downloaded, convergence is complete. The flag is set to false when the VRF is created initially or selectively downloaded to the physical entity. Once the initial download of all the prefixes for the VRF to the physical entity completes, the flag is set to true.")
_CiscoSelectiveVrfDownloadMIBConform_ObjectIdentity = ObjectIdentity
ciscoSelectiveVrfDownloadMIBConform = _CiscoSelectiveVrfDownloadMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 2)
)
_CsvdMIBCompliances_ObjectIdentity = ObjectIdentity
csvdMIBCompliances = _CsvdMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 2, 1)
)
_CsvdMIBGroups_ObjectIdentity = ObjectIdentity
csvdMIBGroups = _CsvdMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 2, 2)
)

# Managed Objects groups

csvdMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 2, 2, 1)
)
csvdMIBGroup.setObjects(
      *(("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdAdminEnable"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdOperEnable"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdCounterDiscontinuityTime"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdStateEntityRole"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdStateEntityRoleLastChange"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdStateEntityRoleTransitions"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdRoleHistorySize"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdRoleHistoryLastIndex"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdRoleHistoryRole"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdRoleHistoryRoleChangeTime"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdPrefixCount"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdLocalPrefixCount"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdRemotePrefixCount"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdTableConvergedFlag"))
)
if mibBuilder.loadTexts:
    csvdMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    csvdMIBGroup.setDescription("A collection of objects providing selective VRF download feature state information to a NMS agent.")

csvdMIBNotificationEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 2, 2, 2)
)
csvdMIBNotificationEnableGroup.setObjects(
    ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdEntityRoleChangeNotificationEnable")
)
if mibBuilder.loadTexts:
    csvdMIBNotificationEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    csvdMIBNotificationEnableGroup.setDescription("A collection of objects for controlling (enabling/disabling) selective VRF download feature notifications to a NMS agent.")


# Notification objects

csvdEntityRoleChangeNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 0, 1)
)
csvdEntityRoleChangeNotification.setObjects(
    ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdStateEntityRole")
)
if mibBuilder.loadTexts:
    csvdEntityRoleChangeNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csvdEntityRoleChangeNotification.setDescription("This notification is sent when the role of the physical entity for a given address family changes. csvdStateEntityRole indicates the role the entity is transitioning to.")


# Notifications groups

csvdMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 2, 2, 3)
)
csvdMIBNotificationGroup.setObjects(
    ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdEntityRoleChangeNotification")
)
if mibBuilder.loadTexts:
    csvdMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csvdMIBNotificationGroup.setDescription("A collection of notifications used for monitoring selective VRF download feature state.")


# Agent capabilities


# Module compliance

csvdMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 775, 2, 1, 1)
)
csvdMIBCompliance.setObjects(
      *(("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdMIBGroup"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdMIBNotificationEnableGroup"),
        ("CISCO-SELECTIVE-VRF-DOWNLOAD-MIB", "csvdMIBNotificationGroup"))
)
if mibBuilder.loadTexts:
    csvdMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csvdMIBCompliance.setDescription("The compliance statement for entities which implement the MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SELECTIVE-VRF-DOWNLOAD-MIB",
    **{"SVDEntityRole": SVDEntityRole,
       "ciscoSelectiveVrfDownloadMIB": ciscoSelectiveVrfDownloadMIB,
       "ciscoSelectiveVrfDownloadMIBNotifs": ciscoSelectiveVrfDownloadMIBNotifs,
       "csvdEntityRoleChangeNotification": csvdEntityRoleChangeNotification,
       "ciscoSelectiveVrfDownloadMIBObjects": ciscoSelectiveVrfDownloadMIBObjects,
       "csvdAdminEnable": csvdAdminEnable,
       "csvdOperEnable": csvdOperEnable,
       "csvdEntityRoleChangeNotificationEnable": csvdEntityRoleChangeNotificationEnable,
       "csvdCounterDiscontinuityTime": csvdCounterDiscontinuityTime,
       "csvdStateTable": csvdStateTable,
       "csvdStateEntry": csvdStateEntry,
       "csvdStateAFI": csvdStateAFI,
       "csvdStateEntityRole": csvdStateEntityRole,
       "csvdStateEntityRoleLastChange": csvdStateEntityRoleLastChange,
       "csvdStateEntityRoleTransitions": csvdStateEntityRoleTransitions,
       "csvdRoleHistory": csvdRoleHistory,
       "csvdRoleHistorySize": csvdRoleHistorySize,
       "csvdRoleHistoryLastIndex": csvdRoleHistoryLastIndex,
       "csvdRoleHistoryTable": csvdRoleHistoryTable,
       "csvdRoleHistoryEntry": csvdRoleHistoryEntry,
       "csvdRoleHistoryIndex": csvdRoleHistoryIndex,
       "csvdRoleHistoryRole": csvdRoleHistoryRole,
       "csvdRoleHistoryRoleChangeTime": csvdRoleHistoryRoleChangeTime,
       "csvdVrfTable": csvdVrfTable,
       "csvdVrfEntry": csvdVrfEntry,
       "csvdVrfName": csvdVrfName,
       "csvdPrefixCount": csvdPrefixCount,
       "csvdLocalPrefixCount": csvdLocalPrefixCount,
       "csvdRemotePrefixCount": csvdRemotePrefixCount,
       "csvdTableConvergedFlag": csvdTableConvergedFlag,
       "ciscoSelectiveVrfDownloadMIBConform": ciscoSelectiveVrfDownloadMIBConform,
       "csvdMIBCompliances": csvdMIBCompliances,
       "csvdMIBCompliance": csvdMIBCompliance,
       "csvdMIBGroups": csvdMIBGroups,
       "csvdMIBGroup": csvdMIBGroup,
       "csvdMIBNotificationEnableGroup": csvdMIBNotificationEnableGroup,
       "csvdMIBNotificationGroup": csvdMIBNotificationGroup}
)
