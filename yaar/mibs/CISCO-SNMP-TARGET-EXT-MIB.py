# SNMP MIB module (CISCO-SNMP-TARGET-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SNMP-TARGET-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:41 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(snmpTargetAddrEntry,
 snmpTargetAddrName) = mibBuilder.importSymbols(
    "SNMP-TARGET-MIB",
    "snmpTargetAddrEntry",
    "snmpTargetAddrName")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSnmpTargetExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 412)
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIB.setRevisions(
        ("2008-11-07 00:00",
         "2007-08-20 00:00",
         "2004-04-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIB.setLastUpdated("200811070000Z")
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIB.setDescription("This MIB is an extension of the SNMP-TARGET-MIB specified in RFC3413. This MIB module contains Cisco-defined extension to the snmpTargetAddrTable to represent information required for IPv6 Address. When Target has Link local or Multicast IPv6 address, the information of the interface on which the notification has to be sent is required. This additional information is provided by this extension MIB. This module also contains definition for set of new variable to hold the address of the host that had sent an unauthentic SNMP message to agent. Glossary of the terms used in this MIB: -------------------------------------- VRF - Virtual Routing and Forwarding. An IP technology that allows multiple instances of routing table to exist in a system and work simultaneously. A VRF consists of an IP routing table, a forwarding table, a set of interfaces that use the forwarding table, and a set of rules and routing protocol parameters that control the information that is included into the routing table.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSnmpTargetExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSnmpTargetExtMIBObjects = _CiscoSnmpTargetExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1)
)
_CExtSnmpTargetAuthAddr_ObjectIdentity = ObjectIdentity
cExtSnmpTargetAuthAddr = _CExtSnmpTargetAuthAddr_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 1)
)
_CExtSnmpTargetAuthInetType_Type = InetAddressType
_CExtSnmpTargetAuthInetType_Object = MibScalar
cExtSnmpTargetAuthInetType = _CExtSnmpTargetAuthInetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 1, 1),
    _CExtSnmpTargetAuthInetType_Type()
)
cExtSnmpTargetAuthInetType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cExtSnmpTargetAuthInetType.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetAuthInetType.setDescription("This contains the type of address cExtSnmpTargetAuthInetAddr holds when a host sends an unauthentic SNMP message.")
_CExtSnmpTargetAuthInetAddr_Type = InetAddress
_CExtSnmpTargetAuthInetAddr_Object = MibScalar
cExtSnmpTargetAuthInetAddr = _CExtSnmpTargetAuthInetAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 1, 2),
    _CExtSnmpTargetAuthInetAddr_Type()
)
cExtSnmpTargetAuthInetAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cExtSnmpTargetAuthInetAddr.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetAuthInetAddr.setDescription("This contains the address of the host from which snmp-agent has received a SNMP message that is not authentic.")
_CExtSnmpTargetAddrTable_Object = MibTable
cExtSnmpTargetAddrTable = _CExtSnmpTargetAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 2)
)
if mibBuilder.loadTexts:
    cExtSnmpTargetAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetAddrTable.setReference("RFC2737: Section 4.1")
if mibBuilder.loadTexts:
    cExtSnmpTargetAddrTable.setDescription("The cExtSnmpTargetAddrTable extends the SNMP-TARGET-MIB's snmpTargetAddrTable for providing info on the type of interface for Link Local or Multicast IPv6 Target Address.")
_CExtSnmpTargetAddrEntry_Object = MibTableRow
cExtSnmpTargetAddrEntry = _CExtSnmpTargetAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cExtSnmpTargetAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetAddrEntry.setDescription("A cExtSnmpTargetAddrTable entry extends snmpTargetAddrTable to provide a new variable to hold the value of interface type. A target which has a link local or a multicast address the variable of this table is valid. Entries are removed when the corresponding entry in the snmpTargetAddrTable is removed.")
_CExtSnmpTargetAddrIntIfIndex_Type = InterfaceIndexOrZero
_CExtSnmpTargetAddrIntIfIndex_Object = MibTableColumn
cExtSnmpTargetAddrIntIfIndex = _CExtSnmpTargetAddrIntIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 2, 1, 1),
    _CExtSnmpTargetAddrIntIfIndex_Type()
)
cExtSnmpTargetAddrIntIfIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cExtSnmpTargetAddrIntIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetAddrIntIfIndex.setDescription("Holds valid ifIndex value of the interface through which the notifications for the target with Multicast/Link local address specified in the snmpTargetAddrTAddress, is sent. If snmpTargetAddrTAddress doesn't hold a Linklocal or a Multicast target address then the value of this object will be zero. For the entries with snmpTargetAddrTAddress having Link Local or Multicast address the snmpTargetAddrStatus cannot be set to valid unless the value for this object holds a valid ifIndex value.")
_CExtSnmpTargetVrfTable_Object = MibTable
cExtSnmpTargetVrfTable = _CExtSnmpTargetVrfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 3)
)
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfTable.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfTable.setReference("D. Levi, P. Meyer and B. Stewart, Section 4.1 'The Management Target MIB Module', RFC-3413, December 2002.")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfTable.setDescription("The cExtSnmpTargetVrfTable extends the snmpTargetAddrTable of the SNMP-TARGET-MIB for providing: - VRF reachability criterion for the SNMP target - VRF filtering criterion for the SNMP target This table is indexed by the target entity snmpTargetAddrName and the associated VRF name cExtSnmpTargetVrfName. Each entry of this table forms a tuple of target and VRF name for which all the VRF related configuration parameters can be specified by corresponding instances of the columnar objects. The reachability of the SNMP target is qualified by the routing context by way of associating VRF Name(s) with it. Restricting only those SNMP notifications that are generated within the context of a VRF to a specific SNMP target is VRF based filtering of notifications. A row in this table cannot be created prior to the creation of row it extends.")
_CExtSnmpTargetVrfEntry_Object = MibTableRow
cExtSnmpTargetVrfEntry = _CExtSnmpTargetVrfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 3, 1)
)
cExtSnmpTargetVrfEntry.setIndexNames(
    (0, "SNMP-TARGET-MIB", "snmpTargetAddrName"),
    (0, "CISCO-SNMP-TARGET-EXT-MIB", "cExtSnmpTargetVrfName"),
)
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfEntry.setDescription("An entry (conceptual row) in the cExtSnmpTargetVrfTable. When an entry in the snmpTargetAddrTable is deleted the corresponding entries in this table are also deleted. A row needs to exist in the cExtSnmpTargetVrfTable for each VRF for which SNMP notifications are to be sent to a particular target address, so that when the same target address is the destination for multiple VRFs, then multiple rows in this table will reference the same target address. However, only one of such multiple rows can be used for routing the SNMP notifications to that target address, i.e., only one of them can have an instance of cExtSnmpTargetVrfRoute with the value 'true'. Thus, any management operation which sets an instance of cExtSnmpTargetVrfRoute to 'true' must also have the effect of setting any other instance of cExtSnmpTargetVrfRoute for the same target address to 'false'.")


class _CExtSnmpTargetVrfName_Type(SnmpAdminString):
    """Custom type cExtSnmpTargetVrfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CExtSnmpTargetVrfName_Type.__name__ = "SnmpAdminString"
_CExtSnmpTargetVrfName_Object = MibTableColumn
cExtSnmpTargetVrfName = _CExtSnmpTargetVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 3, 1, 1),
    _CExtSnmpTargetVrfName_Type()
)
cExtSnmpTargetVrfName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfName.setDescription("This object identifies a human readable string representing the name of the VRF.")


class _CExtSnmpTargetVrfRoute_Type(TruthValue):
    """Custom type cExtSnmpTargetVrfRoute based on TruthValue"""
    defaultValue = 2


_CExtSnmpTargetVrfRoute_Type.__name__ = "TruthValue"
_CExtSnmpTargetVrfRoute_Object = MibTableColumn
cExtSnmpTargetVrfRoute = _CExtSnmpTargetVrfRoute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 3, 1, 2),
    _CExtSnmpTargetVrfRoute_Type()
)
cExtSnmpTargetVrfRoute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfRoute.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfRoute.setDescription("This object specifies whether this VRF (identified by the corresponding instance identifier of cExtSnmpTargetVrfName) should be used for routing the SNMP notifications sent to this target address specified in the value of the corresponding instance of snmpTargetAddrTAddress. The value 'true' indicates that this VRF should be used. The value 'false' indicates that this VRF should not be used.")


class _CExtSnmpTargetVrfFilter_Type(TruthValue):
    """Custom type cExtSnmpTargetVrfFilter based on TruthValue"""
    defaultValue = 1


_CExtSnmpTargetVrfFilter_Type.__name__ = "TruthValue"
_CExtSnmpTargetVrfFilter_Object = MibTableColumn
cExtSnmpTargetVrfFilter = _CExtSnmpTargetVrfFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 3, 1, 3),
    _CExtSnmpTargetVrfFilter_Type()
)
cExtSnmpTargetVrfFilter.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfFilter.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfFilter.setDescription("This object specifies whether SNMP notifications generated in this VRF (identified by the corresponding instance identifier of cExtSnmpTargetVrfName) context should be sent to this target address specified in the value of the corresponding instance of snmpTargetAddrTAddress. By default, the notifications generated in any of the VRFs are allowed to be sent to the configured targets. Setting the value of this object to 'true' defines 'inclusive' filtering policy to allow notifications of a specific VRF while excluding notifications of all other VRFs. The value 'true' indicates that the notifications of this VRF should be sent. The value 'false' indicates that the notifications of this VRF should not be sent.")


class _CExtSnmpTargetVrfStorage_Type(StorageType):
    """Custom type cExtSnmpTargetVrfStorage based on StorageType"""
    defaultValue = 3


_CExtSnmpTargetVrfStorage_Type.__name__ = "StorageType"
_CExtSnmpTargetVrfStorage_Object = MibTableColumn
cExtSnmpTargetVrfStorage = _CExtSnmpTargetVrfStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 3, 1, 4),
    _CExtSnmpTargetVrfStorage_Type()
)
cExtSnmpTargetVrfStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfStorage.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfStorage.setDescription("The storage type for this conceptual row. When the value of an instance of this object is 'permanent', the value of the corresponding instance of all the other objects of this table except cExtSnmpTargetVrfStatus are read-writable. The 'permanent' rows can not be deleted by setting value of the corresponding instance of cExtSnmpTargetVrfStatus to 'destroy'.")
_CExtSnmpTargetVrfStatus_Type = RowStatus
_CExtSnmpTargetVrfStatus_Object = MibTableColumn
cExtSnmpTargetVrfStatus = _CExtSnmpTargetVrfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 3, 1, 5),
    _CExtSnmpTargetVrfStatus_Type()
)
cExtSnmpTargetVrfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfStatus.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpTargetVrfStatus.setDescription("The status of this conceptual row. There are no specific restrictions for setting the value of this object to 'active'. Once the value of this object is set to 'active', the value of the corresponding instance of all other objects of this table can still be modified.")
_CExtSnmpNotifGblTrapSrcIfIndex_Type = InterfaceIndexOrZero
_CExtSnmpNotifGblTrapSrcIfIndex_Object = MibScalar
cExtSnmpNotifGblTrapSrcIfIndex = _CExtSnmpNotifGblTrapSrcIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 4),
    _CExtSnmpNotifGblTrapSrcIfIndex_Type()
)
cExtSnmpNotifGblTrapSrcIfIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cExtSnmpNotifGblTrapSrcIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpNotifGblTrapSrcIfIndex.setDescription("This object specifies the ifIdex value of the source interface to be used for sending TRAP notifications. The value of this object should be a valid 'ifIndex' value. This is a global configuration applied for all TRAP notifications sent by this agent to all the targets. If the source interface is configured for a specific target using the value of corresponding instance of 'cExtSnmpTargetAddrIntIfIndex', then that value takes precedence and will be used for sending the notification. The value of this object being 'zero' implies that there is no source interface configuration for the TRAP notifications at a global level.")
_CExtSnmpNotifGblInformSrcIfIndex_Type = InterfaceIndexOrZero
_CExtSnmpNotifGblInformSrcIfIndex_Object = MibScalar
cExtSnmpNotifGblInformSrcIfIndex = _CExtSnmpNotifGblInformSrcIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 1, 5),
    _CExtSnmpNotifGblInformSrcIfIndex_Type()
)
cExtSnmpNotifGblInformSrcIfIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cExtSnmpNotifGblInformSrcIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cExtSnmpNotifGblInformSrcIfIndex.setDescription("This object specifies the ifIdex value of the source interface to be used for sending INFORM notifications. The value of this object should be a valid 'ifIndex' value. This is a global configuration applied for all INFORM notifications sent by this agent to all the targets. If the source interface is configured for a specific target using the value of corresponding instance of 'cExtSnmpTargetAddrIntIfIndex', then that value takes precedence and will be used for sending the notification. The value of this object being 'zero' implies that there is no source interface configuration for the INFORM notifications at a global level.")
_CiscoSnmpTargetExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSnmpTargetExtMIBConformance = _CiscoSnmpTargetExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 2)
)
_CiscoSnmpTargetExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSnmpTargetExtMIBCompliances = _CiscoSnmpTargetExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 2, 1)
)
_CiscoSnmpTargetExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSnmpTargetExtMIBGroups = _CiscoSnmpTargetExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 2, 2)
)
snmpTargetAddrEntry.registerAugmentions(
    ("CISCO-SNMP-TARGET-EXT-MIB",
     "cExtSnmpTargetAddrEntry")
)
cExtSnmpTargetAddrEntry.setIndexNames(*snmpTargetAddrEntry.getIndexNames())

# Managed Objects groups

ciscoSnmpTargetAuthFailureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 2, 2, 1)
)
ciscoSnmpTargetAuthFailureGroup.setObjects(
      *(("CISCO-SNMP-TARGET-EXT-MIB", "cExtSnmpTargetAuthInetType"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "cExtSnmpTargetAuthInetAddr"))
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetAuthFailureGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnmpTargetAuthFailureGroup.setDescription("The collection of objects which gives information about the recent host that has sent a SNMP message to the agent that is not authentic.")

ciscoSnmpTargetExtMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 2, 2, 2)
)
ciscoSnmpTargetExtMIBGroup.setObjects(
    ("CISCO-SNMP-TARGET-EXT-MIB", "cExtSnmpTargetAddrIntIfIndex")
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIBGroup.setDescription("The collection of objects which give information about the interface through which the notifications are sent out for IPv6 Link-local and Multicast Target address.")

ciscoSnmpTargetExtVrfMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 2, 2, 3)
)
ciscoSnmpTargetExtVrfMIBGroup.setObjects(
      *(("CISCO-SNMP-TARGET-EXT-MIB", "cExtSnmpTargetVrfRoute"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "cExtSnmpTargetVrfFilter"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "cExtSnmpTargetVrfStorage"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "cExtSnmpTargetVrfStatus"))
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtVrfMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtVrfMIBGroup.setDescription("The collection of objects for supporting VRF based configuration for the SNMP targets.")

ciscoSnmpTargetNotifSrcIntGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 2, 2, 4)
)
ciscoSnmpTargetNotifSrcIntGroup.setObjects(
      *(("CISCO-SNMP-TARGET-EXT-MIB", "cExtSnmpNotifGblTrapSrcIfIndex"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "cExtSnmpNotifGblInformSrcIfIndex"))
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetNotifSrcIntGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnmpTargetNotifSrcIntGroup.setDescription("The collection of objects which give information about the interface through which SNMP TRAP and INFORM notifications are sent for all target addresses globally.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSnmpTargetExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 2, 1, 1)
)
ciscoSnmpTargetExtMIBCompliance.setObjects(
      *(("CISCO-SNMP-TARGET-EXT-MIB", "ciscoSnmpTargetExtMIBGroup"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "ciscoSnmpTargetAuthFailureGroup"))
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIBCompliance.setDescription("Compliance for IPv6 address supported by snmpTargetAddrTAddress for Link-Local or Multicast and for holding the recent host address that sent an unauthentic SNMP message in cExtSnmpTargetAuthInetAddr and cExtSnmpTargetAuthInetType.")

ciscoSnmpTargetExtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 2, 1, 2)
)
ciscoSnmpTargetExtMIBComplianceRev1.setObjects(
      *(("CISCO-SNMP-TARGET-EXT-MIB", "ciscoSnmpTargetExtMIBGroup"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "ciscoSnmpTargetAuthFailureGroup"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "ciscoSnmpTargetExtVrfMIBGroup"))
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-SNMP-TARGET-EXT-MIB.")

ciscoSnmpTargetExtMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 412, 2, 1, 3)
)
ciscoSnmpTargetExtMIBComplianceRev2.setObjects(
      *(("CISCO-SNMP-TARGET-EXT-MIB", "ciscoSnmpTargetExtMIBGroup"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "ciscoSnmpTargetAuthFailureGroup"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "ciscoSnmpTargetExtVrfMIBGroup"),
        ("CISCO-SNMP-TARGET-EXT-MIB", "ciscoSnmpTargetNotifSrcIntGroup"))
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSnmpTargetExtMIBComplianceRev2.setDescription("The compliance statement for entities which implement the CISCO-SNMP-TARGET-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SNMP-TARGET-EXT-MIB",
    **{"ciscoSnmpTargetExtMIB": ciscoSnmpTargetExtMIB,
       "ciscoSnmpTargetExtMIBObjects": ciscoSnmpTargetExtMIBObjects,
       "cExtSnmpTargetAuthAddr": cExtSnmpTargetAuthAddr,
       "cExtSnmpTargetAuthInetType": cExtSnmpTargetAuthInetType,
       "cExtSnmpTargetAuthInetAddr": cExtSnmpTargetAuthInetAddr,
       "cExtSnmpTargetAddrTable": cExtSnmpTargetAddrTable,
       "cExtSnmpTargetAddrEntry": cExtSnmpTargetAddrEntry,
       "cExtSnmpTargetAddrIntIfIndex": cExtSnmpTargetAddrIntIfIndex,
       "cExtSnmpTargetVrfTable": cExtSnmpTargetVrfTable,
       "cExtSnmpTargetVrfEntry": cExtSnmpTargetVrfEntry,
       "cExtSnmpTargetVrfName": cExtSnmpTargetVrfName,
       "cExtSnmpTargetVrfRoute": cExtSnmpTargetVrfRoute,
       "cExtSnmpTargetVrfFilter": cExtSnmpTargetVrfFilter,
       "cExtSnmpTargetVrfStorage": cExtSnmpTargetVrfStorage,
       "cExtSnmpTargetVrfStatus": cExtSnmpTargetVrfStatus,
       "cExtSnmpNotifGblTrapSrcIfIndex": cExtSnmpNotifGblTrapSrcIfIndex,
       "cExtSnmpNotifGblInformSrcIfIndex": cExtSnmpNotifGblInformSrcIfIndex,
       "ciscoSnmpTargetExtMIBConformance": ciscoSnmpTargetExtMIBConformance,
       "ciscoSnmpTargetExtMIBCompliances": ciscoSnmpTargetExtMIBCompliances,
       "ciscoSnmpTargetExtMIBCompliance": ciscoSnmpTargetExtMIBCompliance,
       "ciscoSnmpTargetExtMIBComplianceRev1": ciscoSnmpTargetExtMIBComplianceRev1,
       "ciscoSnmpTargetExtMIBComplianceRev2": ciscoSnmpTargetExtMIBComplianceRev2,
       "ciscoSnmpTargetExtMIBGroups": ciscoSnmpTargetExtMIBGroups,
       "ciscoSnmpTargetAuthFailureGroup": ciscoSnmpTargetAuthFailureGroup,
       "ciscoSnmpTargetExtMIBGroup": ciscoSnmpTargetExtMIBGroup,
       "ciscoSnmpTargetExtVrfMIBGroup": ciscoSnmpTargetExtVrfMIBGroup,
       "ciscoSnmpTargetNotifSrcIntGroup": ciscoSnmpTargetNotifSrcIntGroup}
)
