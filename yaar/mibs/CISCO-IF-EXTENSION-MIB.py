# SNMP MIB module (CISCO-IF-EXTENSION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IF-EXTENSION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:51 2026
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

(IfOperStatusReason,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "IfOperStatusReason")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(InterfaceIndexOrZero,
 ifAdminStatus,
 ifIndex,
 ifName,
 ifOperStatus,
 ifType) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifAdminStatus",
    "ifIndex",
    "ifName",
    "ifOperStatus",
    "ifType")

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

ciscoIfExtensionMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276)
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIB.setRevisions(
        ("2021-02-12 00:00",
         "2020-11-03 00:00",
         "2016-12-01 00:00",
         "2013-03-13 00:00",
         "2012-09-05 00:00",
         "2011-06-27 00:00",
         "2009-02-26 00:00",
         "2008-12-09 00:00",
         "2008-10-06 00:00",
         "2008-07-31 00:00",
         "2008-07-08 00:00",
         "2008-06-23 00:00",
         "2007-07-23 00:00",
         "2006-11-01 00:00",
         "2005-04-28 00:00",
         "2005-01-25 00:00",
         "2004-09-08 00:00",
         "2003-11-14 00:00",
         "2003-08-12 00:00",
         "2003-07-17 00:00",
         "2003-06-25 00:00",
         "2002-10-12 00:00",
         "2002-07-24 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIB.setLastUpdated("202102120000Z")
if mibBuilder.loadTexts:
    ciscoIfExtensionMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIfExtensionMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-core-mibs@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoIfExtensionMIB.setDescription("A MIB module for extending the IF-MIB (RFC2863) to add objects which provide additional information about interfaces not available in other MIBS. This MIB replaces the OLD-CISCO-INTERFACES-MIB. GLOSSARY : Virtual Switch - A physical switch partitioned into multiple logical switches. Interface Sharing - An interface can be shared among multiple virtual switches. Speed Group - An interface is capable of operating in any one of the speed range depending on the capability of the hardware. Virtual Link (VL) - Virtual Link is a logical connectivity between two end points. A physical interface can have multiple Virtual Links. No Drop Virtual Link - According to 802.3 standard, No drop specifies lossless service on a virtual link. Drop Virtual Link - According to 802.3 standard, Traffic drop may occur on this virtual Link.")


# Types definitions


# TEXTUAL-CONVENTIONS



class InterfaceIndexList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the 'ifIndex' for a set of 64 interfaces in a module. Each 4 bytes within the value of an object of this type is combined together to represent the interface index of a particular port in the module (i.e., each 4 byte group represents the 'ifIndex' of an interface). The first 4 bytes (byte 1, byte 2, byte 3 and byte 4) combined represent the 'ifIndex' of an interface. While the second 4 bytes (byte 5, byte 6, byte 7 and byte 8) represent the 'ifIndex' for the next interface in the module, and so on. If there are only 'n' interfaces in a set of 64 interfaces in the module, then bytes after the '4n' byte in this object are irrelevant."


class InterfaceOperModeList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the operational mode for a set of 64 interfaces in a module. The operational mode of an interface is represented by the value defined in the textual convention 'InterfaceOperMode' (defined in CISCO-ST-TC). Each 'byte' within the value of an object of this type, specifies the operational mode of an interface in the module. The first byte (byte 1) represents the operational mode of an interface in the module, whose 'ifIndex' is represented by the corresponding instance of 'cieInterfacesIndex' object in its first 4 bytes. The second byte (byte 2) represents the operational mode of an interface in the module, whose 'ifIndex' is represented by the corresponding instance of 'cieInterfacesIndex' object in its second 4 bytes. If there are only 'n' interfaces in a set of 64 interfaces in the module, then bytes after the 'n' byte in this object are irrelevant."


class InterfaceOperCauseList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the operational status cause for a set of 64 interfaces in a module. The operational status cause of an interface is represented by the value defined in the textual convention 'IfOperStatusReason' (defined in CISCO-TC). Each 2 bytes within the value of an object of this type is combined together to represent the operational status cause of a particular interface in the module (i.e., each 2 byte group represents the 'cieIfOperStatusCause' of an interface). The first 2 bytes (byte 1 and byte 2) of this object, represents the operational status cause of an interface in the module, whose 'ifIndex' is represented by the corresponding instance of 'cieInterfacesIndex' object in its first 4 bytes. The next 2 bytes (byte 3 and byte 4) of this object, represents the operational status cause of an interface in the module, whose 'ifIndex' is represented by the corresponding instance of 'cieInterfacesIndex' object in the next 4 bytes respectively. If there are only 'n' interfaces in a set of 64 interfaces in the module, then bytes after the '2n' byte in this object are irrelevant."


class InterfaceOwnershipList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the status for a set of 64 interfaces in a module regarding whether or not each interface is administratively assigned a name of the current owner of the interface resource as per the object cieIfOwner, defined on that interface. Each 'bit' within the value of an object of this type, specifies whether the corresponding interface on the module has been administratively assigned a name of the current owner of the interface resource. In other words, each bit represents whether the corresponding interface is 'owned' or not. This bit is set to 1 if the interface is owned. It is 0 otherwise. The first bit (bit 1) in byte 1 represents whether the interface, whose 'ifIndex' is represented by the corresponding instance of 'cieInterfacesIndex' object in its first 4 bytes, is owned or not. The second byte (byte 2) in byte 2 represents whether the interface, whose 'ifIndex' is represented by the corresponding instance of 'cieInterfacesIndex' object in its second 4 bytes, is owned or not. If there are only 'n' interfaces in a set of 64 interfaces in the module, then bits after the 'n' bit in this object are irrelevant and set to 0."


class IfIndexPersistenceState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enable", 2),
          ("global", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to define the state of ifIndex Persistence for both global as well as interface level. The global object, cieIfIndexGlobalPersistence can have two state of ifIndex Persistence i.e. either enable or disable. At interface level, the object cieIfIndexPersistenceControl can take all the three values enable/disable/global."


# MIB Managed Objects in the order of their OIDs

_CiscoIfExtensionMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoIfExtensionMIBNotifications = _CiscoIfExtensionMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 0)
)
_CiscoIfExtensionMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIfExtensionMIBObjects = _CiscoIfExtensionMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1)
)
_CiscoIfExtensionStats_ObjectIdentity = ObjectIdentity
ciscoIfExtensionStats = _CiscoIfExtensionStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1)
)
_CieIfPacketStatsTable_Object = MibTable
cieIfPacketStatsTable = _CieIfPacketStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cieIfPacketStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cieIfPacketStatsTable.setDescription("This table contains interface packet statistics which are not available in IF-MIB(RFC2863). As an example, some interfaces to which objects in this table are applicable are as follows : o Ethernet o FastEthernet o ATM o BRI o Sonet o GigabitEthernet Some objects defined in this table may be applicable to physical interfaces only. As a result, this table may be sparse for some logical interfaces.")
_CieIfPacketStatsEntry_Object = MibTableRow
cieIfPacketStatsEntry = _CieIfPacketStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1)
)
cieIfPacketStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cieIfPacketStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieIfPacketStatsEntry.setDescription("An entry into the cieIfPacketStatsTable.")
_CieIfLastInTime_Type = Gauge32
_CieIfLastInTime_Object = MibTableColumn
cieIfLastInTime = _CieIfLastInTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 1),
    _CieIfLastInTime_Type()
)
cieIfLastInTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfLastInTime.setStatus("current")
if mibBuilder.loadTexts:
    cieIfLastInTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cieIfLastInTime.setDescription("This object represents the elapsed time in milliseconds since last protocol input packet was received. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfLastOutTime_Type = Gauge32
_CieIfLastOutTime_Object = MibTableColumn
cieIfLastOutTime = _CieIfLastOutTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 2),
    _CieIfLastOutTime_Type()
)
cieIfLastOutTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfLastOutTime.setStatus("current")
if mibBuilder.loadTexts:
    cieIfLastOutTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cieIfLastOutTime.setDescription("This object represents the elapsed time in milliseconds since last protocol output packet was transmitted. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfLastOutHangTime_Type = Gauge32
_CieIfLastOutHangTime_Object = MibTableColumn
cieIfLastOutHangTime = _CieIfLastOutHangTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 3),
    _CieIfLastOutHangTime_Type()
)
cieIfLastOutHangTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfLastOutHangTime.setStatus("current")
if mibBuilder.loadTexts:
    cieIfLastOutHangTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cieIfLastOutHangTime.setDescription("This object represents the elapsed time in milliseconds since last protocol output packet could not be successfully transmitted. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfInRuntsErrs_Type = Counter32
_CieIfInRuntsErrs_Object = MibTableColumn
cieIfInRuntsErrs = _CieIfInRuntsErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 4),
    _CieIfInRuntsErrs_Type()
)
cieIfInRuntsErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfInRuntsErrs.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInRuntsErrs.setDescription("The number of packets input on a particular physical interface which were dropped as they were smaller than the minimum allowable physical media limit. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfInGiantsErrs_Type = Counter32
_CieIfInGiantsErrs_Object = MibTableColumn
cieIfInGiantsErrs = _CieIfInGiantsErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 5),
    _CieIfInGiantsErrs_Type()
)
cieIfInGiantsErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfInGiantsErrs.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInGiantsErrs.setDescription("The number of input packets on a particular physical interface which were dropped as they were larger than the ifMtu (largest permitted size of a packet which can be sent/received on an interface). Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfInFramingErrs_Type = Counter32
_CieIfInFramingErrs_Object = MibTableColumn
cieIfInFramingErrs = _CieIfInFramingErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 6),
    _CieIfInFramingErrs_Type()
)
cieIfInFramingErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfInFramingErrs.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInFramingErrs.setDescription("The number of input packets on a physical interface which were misaligned or had framing errors. This happens when the format of the incoming packet on a physical interface is incorrect. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfInOverrunErrs_Type = Counter32
_CieIfInOverrunErrs_Object = MibTableColumn
cieIfInOverrunErrs = _CieIfInOverrunErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 7),
    _CieIfInOverrunErrs_Type()
)
cieIfInOverrunErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfInOverrunErrs.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInOverrunErrs.setDescription("The number of input packets which arrived on a particular physical interface which were too quick for the hardware to receive and hence the receiver ran out of buffers. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfInIgnored_Type = Counter32
_CieIfInIgnored_Object = MibTableColumn
cieIfInIgnored = _CieIfInIgnored_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 8),
    _CieIfInIgnored_Type()
)
cieIfInIgnored.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfInIgnored.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInIgnored.setDescription("The number of input packets which were simply ignored by this physical interface due to insufficient resources to handle the incoming packets. For example, this could indicate that the input receive buffers are not available or that the receiver lost a packet. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfInAbortErrs_Type = Counter32
_CieIfInAbortErrs_Object = MibTableColumn
cieIfInAbortErrs = _CieIfInAbortErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 9),
    _CieIfInAbortErrs_Type()
)
cieIfInAbortErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfInAbortErrs.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInAbortErrs.setDescription("Number of input packets which were dropped because the receiver aborted. Examples of this could be when an abort sequence aborted the input frame or when there is a collision in an ethernet segment. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfInputQueueDrops_Type = Counter32
_CieIfInputQueueDrops_Object = MibTableColumn
cieIfInputQueueDrops = _CieIfInputQueueDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 10),
    _CieIfInputQueueDrops_Type()
)
cieIfInputQueueDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfInputQueueDrops.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInputQueueDrops.setDescription("The number of input packets which were dropped. Some reasons why this object could be incremented are: o Input queue is full. o Errors at the receiver hardware while receiving the packet. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfOutputQueueDrops_Type = Counter32
_CieIfOutputQueueDrops_Object = MibTableColumn
cieIfOutputQueueDrops = _CieIfOutputQueueDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 11),
    _CieIfOutputQueueDrops_Type()
)
cieIfOutputQueueDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfOutputQueueDrops.setStatus("current")
if mibBuilder.loadTexts:
    cieIfOutputQueueDrops.setDescription("This object indicates the number of output packets dropped by the interface even though no error had been detected to prevent them being transmitted. The packet could be dropped for many reasons, which could range from the interface being down to errors in the format of the packet. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfPacketDiscontinuityTime.")
_CieIfPacketDiscontinuityTime_Type = TimeStamp
_CieIfPacketDiscontinuityTime_Object = MibTableColumn
cieIfPacketDiscontinuityTime = _CieIfPacketDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 1, 1, 12),
    _CieIfPacketDiscontinuityTime_Type()
)
cieIfPacketDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfPacketDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cieIfPacketDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which this interface's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a value of zero.")
_CieIfInterfaceTable_Object = MibTable
cieIfInterfaceTable = _CieIfInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cieIfInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInterfaceTable.setDescription("This table contains objects which provide more information about interface properties not available in IF-MIB (RFC 2863). Some objects defined in this table may be applicable to physical interfaces only. As a result, this table may be sparse for logical interfaces.")
_CieIfInterfaceEntry_Object = MibTableRow
cieIfInterfaceEntry = _CieIfInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1)
)
cieIfInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cieIfInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInterfaceEntry.setDescription("An entry into the cieIfInterfaceTable.")
_CieIfResetCount_Type = Counter32
_CieIfResetCount_Object = MibTableColumn
cieIfResetCount = _CieIfResetCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 1),
    _CieIfResetCount_Type()
)
cieIfResetCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfResetCount.setStatus("current")
if mibBuilder.loadTexts:
    cieIfResetCount.setDescription("The number of times the interface was internally reset and brought up. Some of the actions which can cause this counter to increment are : o Bringing an interface up using the interface CLI command. o Clearing the interface with the exec CLI command. o Bringing the interface up via SNMP. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfInterfaceDiscontinuityTime.")
_CieIfKeepAliveEnabled_Type = TruthValue
_CieIfKeepAliveEnabled_Object = MibTableColumn
cieIfKeepAliveEnabled = _CieIfKeepAliveEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 2),
    _CieIfKeepAliveEnabled_Type()
)
cieIfKeepAliveEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfKeepAliveEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cieIfKeepAliveEnabled.setDescription("A keepalive is a small, layer-2 message that is transmitted by a network device to let directly-connected network devices know of its presence. This object returns 'true' if keepalives are enabled on this interface. If keepalives are not enabled, 'false' is returned. Setting this object to TRUE or FALSE enables or disables (respectively) keepalive on this interface.")
_CieIfStateChangeReason_Type = SnmpAdminString
_CieIfStateChangeReason_Object = MibTableColumn
cieIfStateChangeReason = _CieIfStateChangeReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 3),
    _CieIfStateChangeReason_Type()
)
cieIfStateChangeReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfStateChangeReason.setStatus("current")
if mibBuilder.loadTexts:
    cieIfStateChangeReason.setDescription("This object displays a human-readable textual string which describes the cause of the last state change of the interface. Examples of the values this object can take are: o 'Lost Carrier' o 'administratively down' o 'up' o 'down'")
_CieIfCarrierTransitionCount_Type = Counter32
_CieIfCarrierTransitionCount_Object = MibTableColumn
cieIfCarrierTransitionCount = _CieIfCarrierTransitionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 4),
    _CieIfCarrierTransitionCount_Type()
)
cieIfCarrierTransitionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfCarrierTransitionCount.setStatus("current")
if mibBuilder.loadTexts:
    cieIfCarrierTransitionCount.setDescription("Number of times interface saw the carrier signal transition. For example, if a T1 line is unplugged, then framer will detect the loss of signal (LOS) on the line and will count it as a transition. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cieIfInterfaceDiscontinuityTime.")
_CieIfInterfaceDiscontinuityTime_Type = TimeStamp
_CieIfInterfaceDiscontinuityTime_Object = MibTableColumn
cieIfInterfaceDiscontinuityTime = _CieIfInterfaceDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 5),
    _CieIfInterfaceDiscontinuityTime_Type()
)
cieIfInterfaceDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfInterfaceDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInterfaceDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which this interface's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a value of zero.")


class _CieIfDhcpMode_Type(TruthValue):
    """Custom type cieIfDhcpMode based on TruthValue"""
    defaultValue = 2


_CieIfDhcpMode_Type.__name__ = "TruthValue"
_CieIfDhcpMode_Object = MibTableColumn
cieIfDhcpMode = _CieIfDhcpMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 6),
    _CieIfDhcpMode_Type()
)
cieIfDhcpMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfDhcpMode.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDhcpMode.setDescription("The DHCP mode configured by the administrator. If 'true' the DHCP is enabled. In which case an IP address is requested in DHCP. This is in addition to any that are configured by the administrator in 'ciiIPAddressTable' or 'ciiIPIfAddressTable' in CISCO-IP-IF-MIB. If 'false' the DHCP is disabled. In which case all IP addresses are configured by the administrator in 'ciiIPAddressTable' or 'ciiIPIfAddressTable'. For interfaces, for which DHCP cannot be or is not supported, then this object has the value 'false'.")


class _CieIfMtu_Type(Integer32):
    """Custom type cieIfMtu based on Integer32"""
    defaultValue = 1500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(40, 2147483647),
    )


_CieIfMtu_Type.__name__ = "Integer32"
_CieIfMtu_Object = MibTableColumn
cieIfMtu = _CieIfMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 7),
    _CieIfMtu_Type()
)
cieIfMtu.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfMtu.setStatus("current")
if mibBuilder.loadTexts:
    cieIfMtu.setDescription("The MTU configured by the administrator. This object is exactly same as 'ifMtu' in ifTable from IF-MIB for the same ifIndex value , except that it is configurable by the administrator. For more description of this object refer to 'ifMtu' in IF-MIB.")


class _CieIfContextName_Type(OctetString):
    """Custom type cieIfContextName based on OctetString"""
    defaultValue = OctetString("")

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CieIfContextName_Type.__name__ = "OctetString"
_CieIfContextName_Object = MibTableColumn
cieIfContextName = _CieIfContextName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 8),
    _CieIfContextName_Type()
)
cieIfContextName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfContextName.setStatus("current")
if mibBuilder.loadTexts:
    cieIfContextName.setDescription("The ContextName denotes the interface 'context' and is used to logically separate the MIB management. RFC 2571 and RFC 2737 describe this approach. When the agent supports a different SNMP context, as detailed in RFC 2571 and RFC 2737, for different interfaces, then the value of this object specifies the context name used for this interface.")
_CieIfOperStatusCause_Type = IfOperStatusReason
_CieIfOperStatusCause_Object = MibTableColumn
cieIfOperStatusCause = _CieIfOperStatusCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 9),
    _CieIfOperStatusCause_Type()
)
cieIfOperStatusCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfOperStatusCause.setStatus("current")
if mibBuilder.loadTexts:
    cieIfOperStatusCause.setDescription("This object represents the detailed operational cause reason for the current operational state of the interface. The current operational state of the interface is given by the 'ifOperStatus' defined in IF-MIB. The corresponding instance of 'cieIfOperStatusCauseDescr' must be used to get the information about the operational cause value mentioned in this object. For interfaces whose 'ifOperStatus' is 'down' the objects 'cieIfOperStatusCause' and 'cieIfOperStatusCauseDescr' together provides the information about the operational cause reason and the description of the cause. The value of this object will be 'none' for all the 'ifOperStatus' values except for 'down'. Its value will be one status cause defined in the 'IfOperStatusReason' textual convention if 'ifOperStatus' is 'down'. The value of this object will be 'other' if the operational status cause is not one defined in 'IfOperStatusReason'.")
_CieIfOperStatusCauseDescr_Type = SnmpAdminString
_CieIfOperStatusCauseDescr_Object = MibTableColumn
cieIfOperStatusCauseDescr = _CieIfOperStatusCauseDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 10),
    _CieIfOperStatusCauseDescr_Type()
)
cieIfOperStatusCauseDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfOperStatusCauseDescr.setStatus("current")
if mibBuilder.loadTexts:
    cieIfOperStatusCauseDescr.setDescription("The description for the cause of current operational state of the interface, given by the object 'cieIfOperStatusCause'. For an interface whose 'ifOperStatus' is not 'down' the value of this object will be 'none'.")
_CieIfSpeedReceive_Type = Gauge32
_CieIfSpeedReceive_Object = MibTableColumn
cieIfSpeedReceive = _CieIfSpeedReceive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 11),
    _CieIfSpeedReceive_Type()
)
cieIfSpeedReceive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfSpeedReceive.setStatus("current")
if mibBuilder.loadTexts:
    cieIfSpeedReceive.setDescription("An estimate of the interface's current receive bandwidth in bits per second. This object is provided for interface with asymmetric interface speeds like ADSL and should be used in conjunction with ifSpeed object. For interfaces which do not vary in bandwidth or for those where no accurate estimation can be made, this object should contain the nominal bandwidth. If the bandwidth of the interface is greater than the maximum value reportable by this object then this object should report its maximum value (4,294,967,295) and ifHighSpeed must be used to report the interace's speed. For a sub-layer which has no concept of bandwidth, this object should be zero.")
_CieIfHighSpeedReceive_Type = Gauge32
_CieIfHighSpeedReceive_Object = MibTableColumn
cieIfHighSpeedReceive = _CieIfHighSpeedReceive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 12),
    _CieIfHighSpeedReceive_Type()
)
cieIfHighSpeedReceive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfHighSpeedReceive.setStatus("current")
if mibBuilder.loadTexts:
    cieIfHighSpeedReceive.setDescription("An estimate of the interface's current receive bandwidth in units of 1,000,000 bits per second. If this object reports a value of `n' then the speed of the interface is somewhere in the range of `n-500,000' to `n+499,999'. For interfaces which do not vary in bandwidth or for those where no accurate estimation can be made, this object should contain the nominal bandwidth. For a sub-layer which has no concept of bandwidth, this object should be zero.")


class _CieIfOwner_Type(DisplayString):
    """Custom type cieIfOwner based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 80),
    )


_CieIfOwner_Type.__name__ = "DisplayString"
_CieIfOwner_Object = MibTableColumn
cieIfOwner = _CieIfOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 13),
    _CieIfOwner_Type()
)
cieIfOwner.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfOwner.setStatus("current")
if mibBuilder.loadTexts:
    cieIfOwner.setDescription("This data type is used to model an administratively assigned name of the current owner of the interface resource. This information is taken from the NVT ASCII character set. It is suggested that this name contain one or more of the following: SnmpEngineID, IP address, management station name, network manager's name, location, or phone number. SNMP access control is articulated entirely in terms of the contents of MIB views; access to a particular SNMP object instance depends only upon its presence or absence in a particular MIB view and never upon its value or the value of related object instances. Thus, this object affords resolution of resource contention only among cooperating managers; this object realizes no access control function with respect to uncooperative parties.")


class _CieIfSharedConfig_Type(Integer32):
    """Custom type cieIfSharedConfig based on Integer32"""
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
        *(("notApplicable", 1),
          ("ownerDedicated", 2),
          ("ownerShared", 3),
          ("sharedOnly", 4))
    )


_CieIfSharedConfig_Type.__name__ = "Integer32"
_CieIfSharedConfig_Object = MibTableColumn
cieIfSharedConfig = _CieIfSharedConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 14),
    _CieIfSharedConfig_Type()
)
cieIfSharedConfig.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfSharedConfig.setStatus("current")
if mibBuilder.loadTexts:
    cieIfSharedConfig.setDescription("This object indicates the current configuration of interface sharing on the given interface. 'notApplicable' - the interface sharing configuration on this interface is not applicable. 'ownerDedicated' - the interface is in the dedicated mode to the binding physical interface. 'ownerShared' - the interface is shared amongst virtual switches and this interface physically belongs to a its virtual switch. 'sharedOnly' - the interface is in purely shared mode.")


class _CieIfSpeedGroupConfig_Type(Integer32):
    """Custom type cieIfSpeedGroupConfig based on Integer32"""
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
        *(("notApplicable", 1),
          ("tenG", 2),
          ("oneTwoFourEightG", 3),
          ("twoFourEightSixteenG", 4),
          ("fourEightSixteenThirtyTwoG", 5),
          ("eightSixteenThirtyTwoSixtyFourG", 6))
    )


_CieIfSpeedGroupConfig_Type.__name__ = "Integer32"
_CieIfSpeedGroupConfig_Object = MibTableColumn
cieIfSpeedGroupConfig = _CieIfSpeedGroupConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 15),
    _CieIfSpeedGroupConfig_Type()
)
cieIfSpeedGroupConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfSpeedGroupConfig.setStatus("current")
if mibBuilder.loadTexts:
    cieIfSpeedGroupConfig.setDescription("This object specifies the current speed group configuration on the given interface. 'notApplicable' - the interface speed group configuration on this interface is not applicable. It is a read-only value. '10G' - the interface speed group configuration on this interface as 10G. '1G-2G-4G-8G' - the interface speed group configuration on this interface as 1G-2G-4G-8G. '2G-4G-8G-16G' - the interface speed group configuration on this interface as 2G-4G-8G-16G. '4G-8G-16G-32G' - the interface speed group configuration on this interface as 4G-8G-16G-32G. '8G-16G-32G-64G' - the interface speed group configuration on this interface as 8G-16G-32G-64G.")


class _CieIfTransceiverFrequencyConfig_Type(Integer32):
    """Custom type cieIfTransceiverFrequencyConfig based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("fibreChannel", 2),
          ("ethernet", 3))
    )


_CieIfTransceiverFrequencyConfig_Type.__name__ = "Integer32"
_CieIfTransceiverFrequencyConfig_Object = MibTableColumn
cieIfTransceiverFrequencyConfig = _CieIfTransceiverFrequencyConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 16),
    _CieIfTransceiverFrequencyConfig_Type()
)
cieIfTransceiverFrequencyConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfTransceiverFrequencyConfig.setStatus("current")
if mibBuilder.loadTexts:
    cieIfTransceiverFrequencyConfig.setDescription("This object specifies the current transceiver frequency configuration on the given interface. 'notApplicable' - the interface transceiver frequency configuration on this interface is not applicable. It is a read-only value. 'FibreChannel' - the interface transceiver frequency configuration on this interface as Fibre Channel. 'Ethernet' - the interface transceiver frequency on this interface as Ethernet.")


class _CieIfFillPatternConfig_Type(Integer32):
    """Custom type cieIfFillPatternConfig based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("arbff8G", 1),
          ("idle8G", 2))
    )


_CieIfFillPatternConfig_Type.__name__ = "Integer32"
_CieIfFillPatternConfig_Object = MibTableColumn
cieIfFillPatternConfig = _CieIfFillPatternConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 17),
    _CieIfFillPatternConfig_Type()
)
cieIfFillPatternConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfFillPatternConfig.setStatus("current")
if mibBuilder.loadTexts:
    cieIfFillPatternConfig.setDescription("This object specifies the current switchport fill pattern configuration on the given interface. 'arbff8G' - the inter frame gap fill pattern is ARBFF for 8G speed. 'idle8G' - the inter frame gap fill pattern is IDLE for 8G speed.")


class _CieIfIgnoreBitErrorsConfig_Type(TruthValue):
    """Custom type cieIfIgnoreBitErrorsConfig based on TruthValue"""
    defaultValue = 1


_CieIfIgnoreBitErrorsConfig_Type.__name__ = "TruthValue"
_CieIfIgnoreBitErrorsConfig_Object = MibTableColumn
cieIfIgnoreBitErrorsConfig = _CieIfIgnoreBitErrorsConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 18),
    _CieIfIgnoreBitErrorsConfig_Type()
)
cieIfIgnoreBitErrorsConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfIgnoreBitErrorsConfig.setStatus("current")
if mibBuilder.loadTexts:
    cieIfIgnoreBitErrorsConfig.setDescription("This object specifies the current switchport biterrors configuration on the given interface. If 'true(1)' the ignore bit errors is enabled.In which case the interface ignores bit errors. If 'false(2)' the ignore bit errors is disabled. In which case the interface acts on the bit errors. For interfaces, for which bit errors is not supported, then this object has the value 'true(1)'.")


class _CieIfIgnoreInterruptThresholdConfig_Type(TruthValue):
    """Custom type cieIfIgnoreInterruptThresholdConfig based on TruthValue"""
    defaultValue = 1


_CieIfIgnoreInterruptThresholdConfig_Type.__name__ = "TruthValue"
_CieIfIgnoreInterruptThresholdConfig_Object = MibTableColumn
cieIfIgnoreInterruptThresholdConfig = _CieIfIgnoreInterruptThresholdConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 19),
    _CieIfIgnoreInterruptThresholdConfig_Type()
)
cieIfIgnoreInterruptThresholdConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfIgnoreInterruptThresholdConfig.setStatus("current")
if mibBuilder.loadTexts:
    cieIfIgnoreInterruptThresholdConfig.setDescription("This object specifies the current interrupt threshold configuration on the given interface. 'If 'true(1)' the ignore interrupt thresholds is enabled. In which case the interface ignores interrupt thresholds. If 'false(2)' the ignore interrupt thresholds is disabled. In which case the interface acts on the interrupt thresholds. For interfaces, for which interrupt thresholds is not supported, then this object has the value 'true(1)'.")


class _CieIfDuplexCfgStatus_Type(Integer32):
    """Custom type cieIfDuplexCfgStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("full", 0),
          ("half", 1),
          ("auto", 2),
          ("unsupported", 3))
    )


_CieIfDuplexCfgStatus_Type.__name__ = "Integer32"
_CieIfDuplexCfgStatus_Object = MibTableColumn
cieIfDuplexCfgStatus = _CieIfDuplexCfgStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 20),
    _CieIfDuplexCfgStatus_Type()
)
cieIfDuplexCfgStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfDuplexCfgStatus.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDuplexCfgStatus.setDescription("This object specifies the configured duplex status on the given interface.")


class _CieIfDuplexDetectStatus_Type(Integer32):
    """Custom type cieIfDuplexDetectStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("full", 0),
          ("half", 1),
          ("auto", 2),
          ("unknown", 3),
          ("invalid", 4))
    )


_CieIfDuplexDetectStatus_Type.__name__ = "Integer32"
_CieIfDuplexDetectStatus_Object = MibTableColumn
cieIfDuplexDetectStatus = _CieIfDuplexDetectStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 2, 1, 21),
    _CieIfDuplexDetectStatus_Type()
)
cieIfDuplexDetectStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfDuplexDetectStatus.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDuplexDetectStatus.setDescription("This object specifies the detected duplex status on the given interface.")
_CieIfStatusListTable_Object = MibTable
cieIfStatusListTable = _CieIfStatusListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cieIfStatusListTable.setStatus("current")
if mibBuilder.loadTexts:
    cieIfStatusListTable.setDescription("This table contains objects for providing the 'ifIndex', interface operational mode and interface operational cause for all the interfaces in the modules. This table contains one entry for each 64 interfaces in an module. This table provides efficient way of encoding 'ifIndex', interface operational mode and interface operational cause, from the point of retrieval, by combining the values a set of 64 interfaces in a single MIB object.")
_CieIfStatusListEntry_Object = MibTableRow
cieIfStatusListEntry = _CieIfStatusListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 3, 1)
)
cieIfStatusListEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-IF-EXTENSION-MIB", "cieIfStatusListIndex"),
)
if mibBuilder.loadTexts:
    cieIfStatusListEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieIfStatusListEntry.setDescription("Each entry represents the 'ifIndex', interface operational mode and interface operational cause for a set of 64 interfaces in a module.")


class _CieIfStatusListIndex_Type(Unsigned32):
    """Custom type cieIfStatusListIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 33554432),
    )


_CieIfStatusListIndex_Type.__name__ = "Unsigned32"
_CieIfStatusListIndex_Object = MibTableColumn
cieIfStatusListIndex = _CieIfStatusListIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 3, 1, 1),
    _CieIfStatusListIndex_Type()
)
cieIfStatusListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cieIfStatusListIndex.setStatus("current")
if mibBuilder.loadTexts:
    cieIfStatusListIndex.setDescription("An arbitrary integer value, greater than zero, which identifies a list of 64 interfaces within a module.")
_CieInterfacesIndex_Type = InterfaceIndexList
_CieInterfacesIndex_Object = MibTableColumn
cieInterfacesIndex = _CieInterfacesIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 3, 1, 2),
    _CieInterfacesIndex_Type()
)
cieInterfacesIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieInterfacesIndex.setStatus("current")
if mibBuilder.loadTexts:
    cieInterfacesIndex.setDescription("This object represents the 'ifIndex' for a set of 64 interfaces in the module.")
_CieInterfacesOperMode_Type = InterfaceOperModeList
_CieInterfacesOperMode_Object = MibTableColumn
cieInterfacesOperMode = _CieInterfacesOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 3, 1, 3),
    _CieInterfacesOperMode_Type()
)
cieInterfacesOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieInterfacesOperMode.setStatus("current")
if mibBuilder.loadTexts:
    cieInterfacesOperMode.setDescription("This object represents the operational mode for a set of 64 interfaces in the module.")
_CieInterfacesOperCause_Type = InterfaceOperCauseList
_CieInterfacesOperCause_Object = MibTableColumn
cieInterfacesOperCause = _CieInterfacesOperCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 3, 1, 4),
    _CieInterfacesOperCause_Type()
)
cieInterfacesOperCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieInterfacesOperCause.setStatus("current")
if mibBuilder.loadTexts:
    cieInterfacesOperCause.setDescription("This object represents the operational status cause for a set of 64 interfaces in the module.")
_CieInterfaceOwnershipBitmap_Type = InterfaceOwnershipList
_CieInterfaceOwnershipBitmap_Object = MibTableColumn
cieInterfaceOwnershipBitmap = _CieInterfaceOwnershipBitmap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 3, 1, 5),
    _CieInterfaceOwnershipBitmap_Type()
)
cieInterfaceOwnershipBitmap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieInterfaceOwnershipBitmap.setStatus("current")
if mibBuilder.loadTexts:
    cieInterfaceOwnershipBitmap.setDescription("This object indicates the status for a set of 64 interfaces in a module regarding whether or not each interface is administratively assigned a name of the current owner of the interface resource as per cieIfOwner.")
_CieIfVlStatsTable_Object = MibTable
cieIfVlStatsTable = _CieIfVlStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cieIfVlStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cieIfVlStatsTable.setDescription("This table contains VL (Virtual Link) statistics for a capable interface. Objects defined in this table may be applicable to physical interfaces only.")
_CieIfVlStatsEntry_Object = MibTableRow
cieIfVlStatsEntry = _CieIfVlStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 4, 1)
)
cieIfVlStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cieIfVlStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieIfVlStatsEntry.setDescription("Each row contains managed objects for Virtual Link statistics on interface capable of providing this information.")
_CieIfNoDropVlInPkts_Type = Counter64
_CieIfNoDropVlInPkts_Object = MibTableColumn
cieIfNoDropVlInPkts = _CieIfNoDropVlInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 4, 1, 1),
    _CieIfNoDropVlInPkts_Type()
)
cieIfNoDropVlInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfNoDropVlInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cieIfNoDropVlInPkts.setDescription("This object indicates the number of input packets on all No-Drop Virtual Links belonged to this interface.")
_CieIfNoDropVlInOctets_Type = Counter64
_CieIfNoDropVlInOctets_Object = MibTableColumn
cieIfNoDropVlInOctets = _CieIfNoDropVlInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 4, 1, 2),
    _CieIfNoDropVlInOctets_Type()
)
cieIfNoDropVlInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfNoDropVlInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cieIfNoDropVlInOctets.setDescription("This object indicates the number of input octets on all No-Drop Virtual Links belonged to this interface.")
_CieIfNoDropVlOutPkts_Type = Counter64
_CieIfNoDropVlOutPkts_Object = MibTableColumn
cieIfNoDropVlOutPkts = _CieIfNoDropVlOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 4, 1, 3),
    _CieIfNoDropVlOutPkts_Type()
)
cieIfNoDropVlOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfNoDropVlOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cieIfNoDropVlOutPkts.setDescription("This object indicates the number of output packets on all No-Drop Virtual Links belonged to this interface.")
_CieIfNoDropVlOutOctets_Type = Counter64
_CieIfNoDropVlOutOctets_Object = MibTableColumn
cieIfNoDropVlOutOctets = _CieIfNoDropVlOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 4, 1, 4),
    _CieIfNoDropVlOutOctets_Type()
)
cieIfNoDropVlOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfNoDropVlOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cieIfNoDropVlOutOctets.setDescription("This object indicates the number of output octets on all No-Drop Virtual Links belonged to this interface.")
_CieIfDropVlInPkts_Type = Counter64
_CieIfDropVlInPkts_Object = MibTableColumn
cieIfDropVlInPkts = _CieIfDropVlInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 4, 1, 5),
    _CieIfDropVlInPkts_Type()
)
cieIfDropVlInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfDropVlInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDropVlInPkts.setDescription("This object indicates the number of input packets on all Drop Virtual Links belonged to this interface.")
_CieIfDropVlInOctets_Type = Counter64
_CieIfDropVlInOctets_Object = MibTableColumn
cieIfDropVlInOctets = _CieIfDropVlInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 4, 1, 6),
    _CieIfDropVlInOctets_Type()
)
cieIfDropVlInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfDropVlInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDropVlInOctets.setDescription("This object indicates the number of input octets on all Drop Virtual Links belonged to this interface.")
_CieIfDropVlOutPkts_Type = Counter64
_CieIfDropVlOutPkts_Object = MibTableColumn
cieIfDropVlOutPkts = _CieIfDropVlOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 4, 1, 7),
    _CieIfDropVlOutPkts_Type()
)
cieIfDropVlOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfDropVlOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDropVlOutPkts.setDescription("This object indicates the number of output packets on all Drop Virtual Links belonged to this interface.")
_CieIfDropVlOutOctets_Type = Counter64
_CieIfDropVlOutOctets_Object = MibTableColumn
cieIfDropVlOutOctets = _CieIfDropVlOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 1, 4, 1, 8),
    _CieIfDropVlOutOctets_Type()
)
cieIfDropVlOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfDropVlOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDropVlOutOctets.setDescription("This object indicates the number of output octets on all Drop Virtual Links belonged to this interface.")
_CiscoIfExtSystemConfig_ObjectIdentity = ObjectIdentity
ciscoIfExtSystemConfig = _CiscoIfExtSystemConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2)
)


class _CieSystemMtu_Type(Integer32):
    """Custom type cieSystemMtu based on Integer32"""
    defaultValue = 1500


_CieSystemMtu_Type.__name__ = "Integer32"
_CieSystemMtu_Object = MibScalar
cieSystemMtu = _CieSystemMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 1),
    _CieSystemMtu_Type()
)
cieSystemMtu.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieSystemMtu.setStatus("current")
if mibBuilder.loadTexts:
    cieSystemMtu.setDescription("Global system MTU in octets. This object specifies the MTU on all interfaces. However, the value specified by cieIfMtu takes precedence for an interface, which means that the interface's MTU uses the value specified by cieIfMtu, if it is configured.")


class _CieLinkUpDownEnable_Type(Bits):
    """Custom type cieLinkUpDownEnable based on Bits"""
    defaultBinValue = "1"

    namedValues = NamedValues(
        *(("standard", 0),
          ("cisco", 1))
    )

_CieLinkUpDownEnable_Type.__name__ = "Bits"
_CieLinkUpDownEnable_Object = MibScalar
cieLinkUpDownEnable = _CieLinkUpDownEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 2),
    _CieLinkUpDownEnable_Type()
)
cieLinkUpDownEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieLinkUpDownEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cieLinkUpDownEnable.setDescription("Indicates whether cieLinkUp/cieLinkDown or standard mib-II defined linkUp/Down or both, notifications should be generated for the interfaces in the system. 'standard' - only generate standard defined mib-II linkUp/linkDown notification if 'ifLinkUpDownTrapEnable' for the interface is 'enabled'. 'cisco' - only generate cieLinkUp/cieLinkDown notifications for an interface if the 'ifLinkUpDownTrapEnable' for the interface is 'enabled'. If both bits are selected then linkUp/linkDown and cieLinkUp/cieLinkDown are both generated for an interface if the 'ifLinkUpDownTrapEnable' for the interface is 'enabled'.")


class _CieStandardLinkUpDownVarbinds_Type(Integer32):
    """Custom type cieStandardLinkUpDownVarbinds based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("standard", 1),
          ("additional", 2),
          ("other", 3))
    )


_CieStandardLinkUpDownVarbinds_Type.__name__ = "Integer32"
_CieStandardLinkUpDownVarbinds_Object = MibScalar
cieStandardLinkUpDownVarbinds = _CieStandardLinkUpDownVarbinds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 3),
    _CieStandardLinkUpDownVarbinds_Type()
)
cieStandardLinkUpDownVarbinds.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieStandardLinkUpDownVarbinds.setStatus("deprecated")
if mibBuilder.loadTexts:
    cieStandardLinkUpDownVarbinds.setDescription("Indicates whether to send the extra varbinds in addition to the varbinds defined in linkUp/linkDown notifications. 'standard' - only send the varbinds defined in the standard linkUp/linkDown notification. 'additional' - send the extra varbinds in addition to the defined ones. 'other' - any other config not covered by the above. This value is read-only.")


class _CieIfIndexPersistence_Type(TruthValue):
    """Custom type cieIfIndexPersistence based on TruthValue"""
    defaultValue = 2


_CieIfIndexPersistence_Type.__name__ = "TruthValue"
_CieIfIndexPersistence_Object = MibScalar
cieIfIndexPersistence = _CieIfIndexPersistence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 4),
    _CieIfIndexPersistence_Type()
)
cieIfIndexPersistence.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfIndexPersistence.setStatus("deprecated")
if mibBuilder.loadTexts:
    cieIfIndexPersistence.setDescription("This object specifies whether ifIndex values persist across reinitialization of the device. ifIndex persistence means that the mapping between the ifDescr object values and the ifIndex object values will be retained across reboots. Applications such as device inventory, billing, and fault detection depend on the maintenance of the correspondence between particular ifIndex values and their interfaces. During reboot or insertion of a new card, the data to correlate the interfaces to the ifIndex may become invalid in absence of ifIndex persistence feature. ifIndex persistence for an interface ensures ifIndex value for the interface will remain the same after a system reboot. Hence, this feature allows users to avoid the workarounds required for consistent interface identification across reinitialization. Due to change in syntax, this object is deprecated by cieIfIndexGlobalPersistence.")
_CieIfIndexPersistenceTable_Object = MibTable
cieIfIndexPersistenceTable = _CieIfIndexPersistenceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cieIfIndexPersistenceTable.setStatus("current")
if mibBuilder.loadTexts:
    cieIfIndexPersistenceTable.setDescription("This table lists configuration data relating to ifIndex persistence. This table has a sparse dependent relationship on the ifTable, containing a row for each ifEntry corresponding to an interface for which ifIndex persistence is supported.")
_CieIfIndexPersistenceEntry_Object = MibTableRow
cieIfIndexPersistenceEntry = _CieIfIndexPersistenceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 5, 1)
)
cieIfIndexPersistenceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cieIfIndexPersistenceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieIfIndexPersistenceEntry.setDescription("Each entry represents ifindex persistence configuration for an interface specified by ifIndex. Whenever an interface which supports ifindex persistence is created/destroyed in the ifTable, the corresponding ifindex persistence entry is created/destroyed respectively. Some of the interfaces may not support ifindex persistence, for example, a dynamic interface, such as a PPP connection or a IP subscriber interface.")


class _CieIfIndexPersistenceEnabled_Type(TruthValue):
    """Custom type cieIfIndexPersistenceEnabled based on TruthValue"""
    defaultValue = 1


_CieIfIndexPersistenceEnabled_Type.__name__ = "TruthValue"
_CieIfIndexPersistenceEnabled_Object = MibTableColumn
cieIfIndexPersistenceEnabled = _CieIfIndexPersistenceEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 5, 1, 1),
    _CieIfIndexPersistenceEnabled_Type()
)
cieIfIndexPersistenceEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfIndexPersistenceEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cieIfIndexPersistenceEnabled.setDescription("This object specifies whether the interface's ifIndex value persist across reinitialization. Due to change in syntax, this object is deprecated by cieIfIndexPersistenceControl.")


class _CieIfIndexPersistenceControl_Type(IfIndexPersistenceState):
    """Custom type cieIfIndexPersistenceControl based on IfIndexPersistenceState"""
    defaultValue = 3


_CieIfIndexPersistenceControl_Type.__name__ = "IfIndexPersistenceState"
_CieIfIndexPersistenceControl_Object = MibTableColumn
cieIfIndexPersistenceControl = _CieIfIndexPersistenceControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 5, 1, 2),
    _CieIfIndexPersistenceControl_Type()
)
cieIfIndexPersistenceControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfIndexPersistenceControl.setStatus("current")
if mibBuilder.loadTexts:
    cieIfIndexPersistenceControl.setDescription("This object specifies whether the interface's ifIndex value persist across reinitialization. In global state, the interface uses the global setting data for persistence i.e. cieIfIndexGlobalPersistence.")


class _CieDelayedLinkUpDownNotifEnable_Type(TruthValue):
    """Custom type cieDelayedLinkUpDownNotifEnable based on TruthValue"""
    defaultValue = 2


_CieDelayedLinkUpDownNotifEnable_Type.__name__ = "TruthValue"
_CieDelayedLinkUpDownNotifEnable_Object = MibScalar
cieDelayedLinkUpDownNotifEnable = _CieDelayedLinkUpDownNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 6),
    _CieDelayedLinkUpDownNotifEnable_Type()
)
cieDelayedLinkUpDownNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotifEnable.setDescription("This object specifies whether the system generates a cieDelayedLinkUpDownNotif notification.")


class _CieDelayedLinkUpDownNotifDelay_Type(Unsigned32):
    """Custom type cieDelayedLinkUpDownNotifDelay based on Unsigned32"""
    defaultValue = 4

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CieDelayedLinkUpDownNotifDelay_Type.__name__ = "Unsigned32"
_CieDelayedLinkUpDownNotifDelay_Object = MibScalar
cieDelayedLinkUpDownNotifDelay = _CieDelayedLinkUpDownNotifDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 7),
    _CieDelayedLinkUpDownNotifDelay_Type()
)
cieDelayedLinkUpDownNotifDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotifDelay.setStatus("current")
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotifDelay.setUnits("minutes")
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotifDelay.setDescription("This object specifies the interval of time an interface's operational status must remain stable following a transition before the system will generate a cieDelayedLinkUpDownNotif.")


class _CieIfIndexGlobalPersistence_Type(IfIndexPersistenceState):
    """Custom type cieIfIndexGlobalPersistence based on IfIndexPersistenceState"""
    defaultValue = 1


_CieIfIndexGlobalPersistence_Type.__name__ = "IfIndexPersistenceState"
_CieIfIndexGlobalPersistence_Object = MibScalar
cieIfIndexGlobalPersistence = _CieIfIndexGlobalPersistence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 8),
    _CieIfIndexGlobalPersistence_Type()
)
cieIfIndexGlobalPersistence.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfIndexGlobalPersistence.setStatus("current")
if mibBuilder.loadTexts:
    cieIfIndexGlobalPersistence.setDescription("This object specifies whether ifIndex values persist across reinitialization of the device. ifIndex persistence means that the mapping between the ifDescr object values and the ifIndex object values will be retained across reboots. Applications such as device inventory, billing, and fault detection depend on the maintenance of the correspondence between particular ifIndex values and their interfaces. During reboot or insertion of a new card, the data to correlate the interfaces to the ifIndex may become invalid in absence of ifIndex persistence feature. ifIndex persistence for an interface ensures ifIndex value for the interface will remain the same after a system reboot. Hence, this feature allows users to avoid the workarounds required for consistent interface identification across reinitialization. The allowed values for this object are either enable or disable. global value is not allowed.")


class _CieLinkUpDownConfig_Type(Bits):
    """Custom type cieLinkUpDownConfig based on Bits"""
    namedValues = NamedValues(
        *(("standardLinkUp", 0),
          ("standardLinkDown", 1),
          ("additionalLinkUp", 2),
          ("additionalLinkDown", 3),
          ("ciscoLinkUp", 4),
          ("ciscoLinkDown", 5))
    )

_CieLinkUpDownConfig_Type.__name__ = "Bits"
_CieLinkUpDownConfig_Object = MibScalar
cieLinkUpDownConfig = _CieLinkUpDownConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 2, 9),
    _CieLinkUpDownConfig_Type()
)
cieLinkUpDownConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieLinkUpDownConfig.setStatus("current")
if mibBuilder.loadTexts:
    cieLinkUpDownConfig.setDescription("This object specifies whether standard mib-II defined linkUp/ linkDown, extended linkUp/linkDown (with extra varbinds in addition to the varbinds defined in linkUp/linkDown) or cieLinkUp/cieLinkDown notifications should be generated for the interfaces in the system. 'standardLinkUp' - generate standard defined mib-II linkUp notification if 'ifLinkUpDownTrapEnable' for the interface is 'enabled'. 'standardLinkDown' - generate standard defined mib-II linkDown notification if 'ifLinkUpDownTrapEnable' for the interface is 'enabled'. 'additionalLinkUp' - generate linkUp notification with additional varbinds if 'ifLinkUpDownTrapEnable' for the interface is 'enabled'. 'additionalLinkDown' - generate linkDown notification with additional varbinds if 'ifLinkUpDownTrapEnable' for the interface is 'enabled'. 'ciscoLinkUp' - generate cieLinkUp notification if the 'ifLinkUpDownTrapEnable' for the interface is 'enabled'. 'ciscoLinkDown' - generate cieLinkDown notification if the 'ifLinkUpDownTrapEnable' for the interface is 'enabled'. If multiple bits are set then multiple notifications will be generated for an interface if the 'ifLinkUpDownTrapEnable' for the interface is 'enabled'.")
_CiscoIfExtDot1qCustomEtherType_ObjectIdentity = ObjectIdentity
ciscoIfExtDot1qCustomEtherType = _CiscoIfExtDot1qCustomEtherType_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 3)
)
_CieIfDot1qCustomEtherTypeTable_Object = MibTable
cieIfDot1qCustomEtherTypeTable = _CieIfDot1qCustomEtherTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cieIfDot1qCustomEtherTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDot1qCustomEtherTypeTable.setDescription("A list of the interfaces that support the 802.1q custom Ethertype feature.")
_CieIfDot1qCustomEtherTypeEntry_Object = MibTableRow
cieIfDot1qCustomEtherTypeEntry = _CieIfDot1qCustomEtherTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 3, 1, 1)
)
cieIfDot1qCustomEtherTypeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cieIfDot1qCustomEtherTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDot1qCustomEtherTypeEntry.setDescription("An entry containing the custom EtherType information for the interface. Only interfaces with custom 802.1q ethertype control are listed in the table.")


class _CieIfDot1qCustomAdminEtherType_Type(Integer32):
    """Custom type cieIfDot1qCustomAdminEtherType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CieIfDot1qCustomAdminEtherType_Type.__name__ = "Integer32"
_CieIfDot1qCustomAdminEtherType_Object = MibTableColumn
cieIfDot1qCustomAdminEtherType = _CieIfDot1qCustomAdminEtherType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 3, 1, 1, 1),
    _CieIfDot1qCustomAdminEtherType_Type()
)
cieIfDot1qCustomAdminEtherType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfDot1qCustomAdminEtherType.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDot1qCustomAdminEtherType.setDescription("The Dot1qEtherType allow administrator to select a non-standard (other than 0x8100) 2-byte ethertype for the interface to interoperate with third party vendor's system that do not use the standard 0x8100 ethertype to identify 802.1q-tagged frames. The current administrative value of the 802.1q ethertype for the interface. The administrative 802.1q ethertype value may differ from the operational 802.1q ethertype value. On some platforms, 802.1q ethertype may be assigned per group rather than per port. If multiple ports belong to a port group, the 802.1q ethertype assigned to any of the ports in such group will apply to all ports in the same group. To configure non-standard dot1q ethertype is only recommended when the Cisco device is connected to any third party vendor device. Also be advised that the custom ethertype value needs to be changed in the whole cloud of Cisco device with the same custom ethertype value if the third party device are separated by number of Cisco device in the middle.")


class _CieIfDot1qCustomOperEtherType_Type(Integer32):
    """Custom type cieIfDot1qCustomOperEtherType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CieIfDot1qCustomOperEtherType_Type.__name__ = "Integer32"
_CieIfDot1qCustomOperEtherType_Object = MibTableColumn
cieIfDot1qCustomOperEtherType = _CieIfDot1qCustomOperEtherType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 3, 1, 1, 2),
    _CieIfDot1qCustomOperEtherType_Type()
)
cieIfDot1qCustomOperEtherType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfDot1qCustomOperEtherType.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDot1qCustomOperEtherType.setDescription("The current operational value of the 802.1q ethertype for the interface.")
_CiscoIfExtUtilization_ObjectIdentity = ObjectIdentity
ciscoIfExtUtilization = _CiscoIfExtUtilization_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 4)
)
_CieIfUtilTable_Object = MibTable
cieIfUtilTable = _CieIfUtilTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cieIfUtilTable.setStatus("current")
if mibBuilder.loadTexts:
    cieIfUtilTable.setDescription("This table contains the interface utilization rates for inbound and outbound traffic on an interface.")
_CieIfUtilEntry_Object = MibTableRow
cieIfUtilEntry = _CieIfUtilEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 4, 1, 1)
)
cieIfUtilEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cieIfUtilEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieIfUtilEntry.setDescription("An entry containing utilization rates for the interface. Every interface for which the inbound and outbound traffic information is available has a corresponding entry in this table.")
_CieIfInPktRate_Type = Counter64
_CieIfInPktRate_Object = MibTableColumn
cieIfInPktRate = _CieIfInPktRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 4, 1, 1, 1),
    _CieIfInPktRate_Type()
)
cieIfInPktRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfInPktRate.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInPktRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    cieIfInPktRate.setDescription("By default, this is the five minute exponentially-decayed moving average of the inbound packet rate for this interface. However, if the corresponding instance of cieIfInterval is instantiated with a value which specifies an interval different from 5-minutes, then cieIfInPktRate is the exponentially-decayed moving average of inbound packet rate over this different time interval.")
_CieIfInOctetRate_Type = Counter64
_CieIfInOctetRate_Object = MibTableColumn
cieIfInOctetRate = _CieIfInOctetRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 4, 1, 1, 2),
    _CieIfInOctetRate_Type()
)
cieIfInOctetRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfInOctetRate.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInOctetRate.setUnits("octets per second")
if mibBuilder.loadTexts:
    cieIfInOctetRate.setDescription("By default, this is the five minute exponentially-decayed moving average of the inbound octet rate for this interface. However, if the corresponding instance of cieIfInterval is instantiated with a value which specifies an interval different from 5-minutes, then cieIfInOctetRate is the exponentially-decayed moving average of inbound octet rate over this different time interval.")
_CieIfOutPktRate_Type = Counter64
_CieIfOutPktRate_Object = MibTableColumn
cieIfOutPktRate = _CieIfOutPktRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 4, 1, 1, 3),
    _CieIfOutPktRate_Type()
)
cieIfOutPktRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfOutPktRate.setStatus("current")
if mibBuilder.loadTexts:
    cieIfOutPktRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    cieIfOutPktRate.setDescription("By default, this is the five minute exponentially-decayed moving average of the outbound packet rate for this interface. However, if the corresponding instance of cieIfInterval is instantiated with a value which specifies an interval different from 5-minutes, then cieIfOutPktRate is the exponentially-decayed moving average of outbound packet rate over this different time interval.")
_CieIfOutOctetRate_Type = Counter64
_CieIfOutOctetRate_Object = MibTableColumn
cieIfOutOctetRate = _CieIfOutOctetRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 4, 1, 1, 4),
    _CieIfOutOctetRate_Type()
)
cieIfOutOctetRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfOutOctetRate.setStatus("current")
if mibBuilder.loadTexts:
    cieIfOutOctetRate.setUnits("octets per second")
if mibBuilder.loadTexts:
    cieIfOutOctetRate.setDescription("By default, this is the five minute exponentially-decayed moving average of the outbound octet rate for this interface. However, if the corresponding instance of cieIfInterval is instantiated with a value which specifies an interval different from 5-minutes, then cieIfOutOctetRate is the exponentially-decayed moving average of outbound octet rate over this different time interval.")


class _CieIfInterval_Type(Unsigned32):
    """Custom type cieIfInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CieIfInterval_Type.__name__ = "Unsigned32"
_CieIfInterval_Object = MibTableColumn
cieIfInterval = _CieIfInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 4, 1, 1, 5),
    _CieIfInterval_Type()
)
cieIfInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cieIfInterval.setStatus("current")
if mibBuilder.loadTexts:
    cieIfInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cieIfInterval.setDescription("This object specifies the time interval over which the inbound and outbound traffic rates are calculated for this interface.")
_CiscoIfExtDot1dBaseMapping_ObjectIdentity = ObjectIdentity
ciscoIfExtDot1dBaseMapping = _CiscoIfExtDot1dBaseMapping_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 5)
)
_CieIfDot1dBaseMappingTable_Object = MibTable
cieIfDot1dBaseMappingTable = _CieIfDot1dBaseMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cieIfDot1dBaseMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDot1dBaseMappingTable.setReference("dot1dBasePort is defined in BRIDGE-MIB.")
if mibBuilder.loadTexts:
    cieIfDot1dBaseMappingTable.setDescription("This table contains the mappings of the ifIndex of an interface to its corresponding dot1dBasePort value.")
_CieIfDot1dBaseMappingEntry_Object = MibTableRow
cieIfDot1dBaseMappingEntry = _CieIfDot1dBaseMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 5, 1, 1)
)
cieIfDot1dBaseMappingEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cieIfDot1dBaseMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDot1dBaseMappingEntry.setReference("dot1dBasePort is defined in BRIDGE-MIB.")
if mibBuilder.loadTexts:
    cieIfDot1dBaseMappingEntry.setDescription("An entry containing the mapping between the ifIndex value of an interface and its corresponding dot1dBasePort value. Every interface which has been assigned a dot1dBasePort value by the system has a corresponding entry in this table.")


class _CieIfDot1dBaseMappingPort_Type(Integer32):
    """Custom type cieIfDot1dBaseMappingPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CieIfDot1dBaseMappingPort_Type.__name__ = "Integer32"
_CieIfDot1dBaseMappingPort_Object = MibTableColumn
cieIfDot1dBaseMappingPort = _CieIfDot1dBaseMappingPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 5, 1, 1, 1),
    _CieIfDot1dBaseMappingPort_Type()
)
cieIfDot1dBaseMappingPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfDot1dBaseMappingPort.setStatus("current")
if mibBuilder.loadTexts:
    cieIfDot1dBaseMappingPort.setReference("dot1dBasePort is defined in BRIDGE-MIB.")
if mibBuilder.loadTexts:
    cieIfDot1dBaseMappingPort.setDescription("The dot1dBasePort value for this interface.")
_CiscoIfExtIfNameMapping_ObjectIdentity = ObjectIdentity
ciscoIfExtIfNameMapping = _CiscoIfExtIfNameMapping_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 6)
)
_CieIfNameMappingTable_Object = MibTable
cieIfNameMappingTable = _CieIfNameMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cieIfNameMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    cieIfNameMappingTable.setDescription("This table contains objects for providing the 'ifName' to 'ifIndex' mapping. This table contains one entry for each valid 'ifName' available in the system. Upon the first request, the implementation of this table will get all the available ifNames, and it will populate the entries in this table, it maintains this ifNames in a cache for ~30 seconds.")
_CieIfNameMappingEntry_Object = MibTableRow
cieIfNameMappingEntry = _CieIfNameMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 6, 1, 1)
)
cieIfNameMappingEntry.setIndexNames(
    (0, "CISCO-IF-EXTENSION-MIB", "cieIfName"),
)
if mibBuilder.loadTexts:
    cieIfNameMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieIfNameMappingEntry.setDescription("An entry into the cieIfNameMappingTable.")


class _CieIfName_Type(DisplayString):
    """Custom type cieIfName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 112),
    )


_CieIfName_Type.__name__ = "DisplayString"
_CieIfName_Object = MibTableColumn
cieIfName = _CieIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 6, 1, 1, 1),
    _CieIfName_Type()
)
cieIfName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cieIfName.setStatus("current")
if mibBuilder.loadTexts:
    cieIfName.setDescription("Represents an interface name mentioned in the 'ifName' object of this system.")
_CieIfIndex_Type = InterfaceIndexOrZero
_CieIfIndex_Object = MibTableColumn
cieIfIndex = _CieIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 1, 6, 1, 1, 2),
    _CieIfIndex_Type()
)
cieIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cieIfIndex.setDescription("This object represents the 'ifIndex' corresponding to the interface name mentioned in the 'cieIfName' object of this instance. If the 'ifName' mentioned in the 'cieIfName' object of this instance corresponds to multiple 'ifIndex' values, then the value of this object is the numerically smallest of those multiple 'ifIndex' values.")
_CiscoIfExtensionMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIfExtensionMIBConformance = _CiscoIfExtensionMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2)
)
_CiscoIfExtensionMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIfExtensionMIBCompliances = _CiscoIfExtensionMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1)
)
_CiscoIfExtensionMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIfExtensionMIBGroups = _CiscoIfExtensionMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2)
)

# Managed Objects groups

ciscoIfExtensionTablePacketGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 1)
)
ciscoIfExtensionTablePacketGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfLastInTime"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfLastOutTime"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfLastOutHangTime"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfInRuntsErrs"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfInGiantsErrs"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfInFramingErrs"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfInOverrunErrs"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfInIgnored"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfInAbortErrs"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfInputQueueDrops"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfOutputQueueDrops"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfPacketDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionTablePacketGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtensionTablePacketGroup.setDescription("A collection of objects containing packet statistics for a given interface.")

ciscoIfExtensionTableIntfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 2)
)
ciscoIfExtensionTableIntfGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfResetCount"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfKeepAliveEnabled"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStateChangeReason"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfCarrierTransitionCount"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfInterfaceDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup.setDescription("A collection of objects containing information about properties of interfaces.")

ciscoIfExtensionTableIntfGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 3)
)
ciscoIfExtensionTableIntfGroup1.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfDhcpMode"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfMtu"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfContextName"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup1.setDescription("A collection of objects containing information about properties of interfaces.")

ciscoIfExtensionSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 4)
)
ciscoIfExtensionSystemGroup.setObjects(
    ("CISCO-IF-EXTENSION-MIB", "cieSystemMtu")
)
if mibBuilder.loadTexts:
    ciscoIfExtensionSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtensionSystemGroup.setDescription("A collection of objects providing global system-wise information about interfaces.")

ciscoIfExtDot1qEtherTypeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 5)
)
ciscoIfExtDot1qEtherTypeGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfDot1qCustomAdminEtherType"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfDot1qCustomOperEtherType"))
)
if mibBuilder.loadTexts:
    ciscoIfExtDot1qEtherTypeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtDot1qEtherTypeGroup.setDescription("A collection of objects providing the information about 802.1q custom EtherType on the interface.")

ciscoIfExtUtilizationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 6)
)
ciscoIfExtUtilizationGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfInPktRate"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfInOctetRate"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfOutPktRate"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfOutOctetRate"))
)
if mibBuilder.loadTexts:
    ciscoIfExtUtilizationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtUtilizationGroup.setDescription("A collection of objects containing information about utilization rates of interfaces.")

ciscoIfExtDot1dBaseMappingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 7)
)
ciscoIfExtDot1dBaseMappingGroup.setObjects(
    ("CISCO-IF-EXTENSION-MIB", "cieIfDot1dBaseMappingPort")
)
if mibBuilder.loadTexts:
    ciscoIfExtDot1dBaseMappingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtDot1dBaseMappingGroup.setDescription("A collection of objects containing mapping information about the ifIndex values of interfaces and their dot1dBasePort values.")

ciscoIfExtIfNameMappingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 8)
)
ciscoIfExtIfNameMappingGroup.setObjects(
    ("CISCO-IF-EXTENSION-MIB", "cieIfIndex")
)
if mibBuilder.loadTexts:
    ciscoIfExtIfNameMappingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtIfNameMappingGroup.setDescription("A collection of objects for the 'ifName' to 'ifIndex' mapping.")

ciscoIfExtensionTableIntfGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 9)
)
ciscoIfExtensionTableIntfGroup2.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfDhcpMode"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfMtu"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfContextName"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfOperStatusCause"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfOperStatusCauseDescr"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup2.setDescription("A collection of objects containing information about properties of interfaces.")

cieIfStatusListGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 10)
)
cieIfStatusListGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieInterfacesIndex"),
        ("CISCO-IF-EXTENSION-MIB", "cieInterfacesOperMode"),
        ("CISCO-IF-EXTENSION-MIB", "cieInterfacesOperCause"))
)
if mibBuilder.loadTexts:
    cieIfStatusListGroup.setStatus("current")
if mibBuilder.loadTexts:
    cieIfStatusListGroup.setDescription("A collection of objects containing information about set of interfaces.")

cieLinkUpDownNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 11)
)
cieLinkUpDownNotifEnableGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownEnable"),
        ("CISCO-IF-EXTENSION-MIB", "cieStandardLinkUpDownVarbinds"))
)
if mibBuilder.loadTexts:
    cieLinkUpDownNotifEnableGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cieLinkUpDownNotifEnableGroup.setDescription("A collection of objects to control 'cieLinkUp/cieLinkDown' and standard mib-II defined 'linkUp/linkDown' notifications.")

ciscoIfExtensionAsymmetricalSpeedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 13)
)
ciscoIfExtensionAsymmetricalSpeedGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfSpeedReceive"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfHighSpeedReceive"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionAsymmetricalSpeedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtensionAsymmetricalSpeedGroup.setDescription("An optional group used to provide information on asymmetrical interface speeds.")

ciscoIfExtUtilIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 14)
)
ciscoIfExtUtilIntervalGroup.setObjects(
    ("CISCO-IF-EXTENSION-MIB", "cieIfInterval")
)
if mibBuilder.loadTexts:
    ciscoIfExtUtilIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtUtilIntervalGroup.setDescription("A collection of objects containing information about calculation interval for utilization rate on interfaces.")

cieIfIndexPersistenceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 15)
)
cieIfIndexPersistenceGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfIndexPersistence"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIndexPersistenceEnabled"))
)
if mibBuilder.loadTexts:
    cieIfIndexPersistenceGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cieIfIndexPersistenceGroup.setDescription("A collection of objects containing information about ifIndex Persistence of interfaces. Since cieIfIndexPersistence and cieIfIndexPersistenceEnabled are deprecated, so, cieIfIndexPersistenceGroup containing these two objects are deprecated by cieIfIndexPersistenceControlGroup.")

cieDelayedLinkUpDownNotifNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 16)
)
cieDelayedLinkUpDownNotifNotifEnableGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifEnable"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifDelay"))
)
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotifNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotifNotifEnableGroup.setDescription("The group of objects that help configure the cieDelayedLinkUpDownNotif on the system.")

cieIfIndexPersistenceControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 18)
)
cieIfIndexPersistenceControlGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfIndexGlobalPersistence"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIndexPersistenceControl"))
)
if mibBuilder.loadTexts:
    cieIfIndexPersistenceControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cieIfIndexPersistenceControlGroup.setDescription("A collection of objects containing information about ifIndex Persistence of interfaces.")

ciscoIfExtensionTableIntfGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 19)
)
ciscoIfExtensionTableIntfGroup3.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfDhcpMode"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfMtu"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfContextName"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfOperStatusCause"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfOperStatusCauseDescr"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfOwner"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup3.setDescription("A collection of objects containing information about properties of interfaces.")

cieIfStatusListGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 20)
)
cieIfStatusListGroupSup1.setObjects(
    ("CISCO-IF-EXTENSION-MIB", "cieInterfaceOwnershipBitmap")
)
if mibBuilder.loadTexts:
    cieIfStatusListGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cieIfStatusListGroupSup1.setDescription("Additional objects containing information about a set of interfaces.")

cieIfVlStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 21)
)
cieIfVlStatsGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfNoDropVlInPkts"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfNoDropVlInOctets"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfNoDropVlOutPkts"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfNoDropVlOutOctets"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfDropVlInPkts"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfDropVlInOctets"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfDropVlOutPkts"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfDropVlOutOctets"))
)
if mibBuilder.loadTexts:
    cieIfVlStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cieIfVlStatsGroup.setDescription("Objects containing information about a VL (Virtual Link) statistics on an interface.")

ciscoIfExtensionTableIntfGroup3SupR01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 22)
)
ciscoIfExtensionTableIntfGroup3SupR01.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfSharedConfig"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfSpeedGroupConfig"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup3SupR01.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup3SupR01.setDescription("This group is supplement to ciscoIfExtensionTableIntfGroup3.")

cieLinkUpDownNotifConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 23)
)
cieLinkUpDownNotifConfigGroup.setObjects(
    ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownConfig")
)
if mibBuilder.loadTexts:
    cieLinkUpDownNotifConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cieLinkUpDownNotifConfigGroup.setDescription("A collection of objects to control 'cieLinkUp/cieLinkDown' and standard mib-II defined 'linkUp/linkDown' notifications.")

ciscoIfExtensionTableIntfGroup3SupR02 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 24)
)
ciscoIfExtensionTableIntfGroup3SupR02.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieIfTransceiverFrequencyConfig"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfFillPatternConfig"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIgnoreBitErrorsConfig"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIgnoreInterruptThresholdConfig"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup3SupR02.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfExtensionTableIntfGroup3SupR02.setDescription("This group is supplement to ciscoIfExtensionTableIntfGroup3SupR01.")


# Notification objects

cieLinkDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 0, 1)
)
cieLinkDown.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("IF-MIB", "ifAdminStatus"),
        ("IF-MIB", "ifOperStatus"),
        ("IF-MIB", "ifName"),
        ("IF-MIB", "ifType"))
)
if mibBuilder.loadTexts:
    cieLinkDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cieLinkDown.setDescription("A cisco specific linkDown notification signifies that the SNMP entity, acting in an agent role, has detected that the ifOperStatus object for one of its communication links is about to enter the down state from some other state (but not from the notPresent state). The varbinds for this notification indicate the interface information of the communication link.")

cieLinkUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 0, 2)
)
cieLinkUp.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("IF-MIB", "ifAdminStatus"),
        ("IF-MIB", "ifOperStatus"),
        ("IF-MIB", "ifName"),
        ("IF-MIB", "ifType"))
)
if mibBuilder.loadTexts:
    cieLinkUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cieLinkUp.setDescription("A cisco specific linkUp trap signifies that the SNMP entity, acting in an agent role, has detected that the ifOperStatus object for one of its communication links left the down state and transitioned into some other state (but not into the notPresent state). The varbinds for this notification indicate the interface information of the communication link.")

cieDelayedLinkUpDownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 0, 3)
)
cieDelayedLinkUpDownNotif.setObjects(
      *(("IF-MIB", "ifAdminStatus"),
        ("IF-MIB", "ifOperStatus"),
        ("IF-MIB", "ifName"),
        ("IF-MIB", "ifType"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfOperStatusCause"))
)
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotif.setDescription("This notification indicates when an interface's operational status has transitioned and remained in that state for a time specified by cieDelayedLinkUpDownDelay.")


# Notifications groups

cieLinkUpDownNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 12)
)
cieLinkUpDownNotifGroup.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "cieLinkDown"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUp"))
)
if mibBuilder.loadTexts:
    cieLinkUpDownNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cieLinkUpDownNotifGroup.setDescription("A collection of cisco specific linkUp and linkDown notifications.")

cieDelayedLinkUpDownNotifNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 2, 17)
)
cieDelayedLinkUpDownNotifNotifGroup.setObjects(
    ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotif")
)
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotifNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cieDelayedLinkUpDownNotifNotifGroup.setDescription("A collection for cisco specific delayed trap notifications.")


# Agent capabilities


# Module compliance

ciscoIfExtensionMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 1)
)
ciscoIfExtensionMIBCompliance.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 2)
)
ciscoIfExtensionMIBCompliance1.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup1"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance1.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 3)
)
ciscoIfExtensionMIBCompliance2.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup1"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance2.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 4)
)
ciscoIfExtensionMIBCompliance3.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup1"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance3.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 5)
)
ciscoIfExtensionMIBCompliance4.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup2"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance4.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 6)
)
ciscoIfExtensionMIBCompliance5.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup2"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance5.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 7)
)
ciscoIfExtensionMIBCompliance6.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup2"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionAsymmetricalSpeedGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance6.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 8)
)
ciscoIfExtensionMIBCompliance7.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup2"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionAsymmetricalSpeedGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilIntervalGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance7.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 9)
)
ciscoIfExtensionMIBCompliance8.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup2"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionAsymmetricalSpeedGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilIntervalGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIndexPersistenceGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance8.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 10)
)
ciscoIfExtensionMIBCompliance9.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup2"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionAsymmetricalSpeedGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilIntervalGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifEnableGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance9.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 11)
)
ciscoIfExtensionMIBCompliance10.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup2"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionAsymmetricalSpeedGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilIntervalGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIndexPersistenceControlGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance10.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance10.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance11 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 12)
)
ciscoIfExtensionMIBCompliance11.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionAsymmetricalSpeedGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilIntervalGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIndexPersistenceControlGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup3"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance11.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance11.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance12 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 13)
)
ciscoIfExtensionMIBCompliance12.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionAsymmetricalSpeedGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilIntervalGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIndexPersistenceControlGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup3"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance12.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance12.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance13 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 14)
)
ciscoIfExtensionMIBCompliance13.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionAsymmetricalSpeedGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilIntervalGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIndexPersistenceControlGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroupSup1"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfVlStatsGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup3"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup3SupR01"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance13.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance13.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance14 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 15)
)
ciscoIfExtensionMIBCompliance14.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionAsymmetricalSpeedGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilIntervalGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIndexPersistenceControlGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroupSup1"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfVlStatsGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup3"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup3SupR01"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance14.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance14.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")

ciscoIfExtensionMIBCompliance15 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 276, 2, 1, 16)
)
ciscoIfExtensionMIBCompliance15.setObjects(
      *(("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTablePacketGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionSystemGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1qEtherTypeGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilizationGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtDot1dBaseMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtIfNameMappingGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionAsymmetricalSpeedGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtUtilIntervalGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieDelayedLinkUpDownNotifNotifEnableGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfIndexPersistenceControlGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroup"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfStatusListGroupSup1"),
        ("CISCO-IF-EXTENSION-MIB", "cieIfVlStatsGroup"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup3"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup3SupR01"),
        ("CISCO-IF-EXTENSION-MIB", "ciscoIfExtensionTableIntfGroup3SupR02"),
        ("CISCO-IF-EXTENSION-MIB", "cieLinkUpDownNotifConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance15.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIfExtensionMIBCompliance15.setDescription("The compliance statement for entities which implement the CISCO-IF-EXTENSION-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IF-EXTENSION-MIB",
    **{"InterfaceIndexList": InterfaceIndexList,
       "InterfaceOperModeList": InterfaceOperModeList,
       "InterfaceOperCauseList": InterfaceOperCauseList,
       "InterfaceOwnershipList": InterfaceOwnershipList,
       "IfIndexPersistenceState": IfIndexPersistenceState,
       "ciscoIfExtensionMIB": ciscoIfExtensionMIB,
       "ciscoIfExtensionMIBNotifications": ciscoIfExtensionMIBNotifications,
       "cieLinkDown": cieLinkDown,
       "cieLinkUp": cieLinkUp,
       "cieDelayedLinkUpDownNotif": cieDelayedLinkUpDownNotif,
       "ciscoIfExtensionMIBObjects": ciscoIfExtensionMIBObjects,
       "ciscoIfExtensionStats": ciscoIfExtensionStats,
       "cieIfPacketStatsTable": cieIfPacketStatsTable,
       "cieIfPacketStatsEntry": cieIfPacketStatsEntry,
       "cieIfLastInTime": cieIfLastInTime,
       "cieIfLastOutTime": cieIfLastOutTime,
       "cieIfLastOutHangTime": cieIfLastOutHangTime,
       "cieIfInRuntsErrs": cieIfInRuntsErrs,
       "cieIfInGiantsErrs": cieIfInGiantsErrs,
       "cieIfInFramingErrs": cieIfInFramingErrs,
       "cieIfInOverrunErrs": cieIfInOverrunErrs,
       "cieIfInIgnored": cieIfInIgnored,
       "cieIfInAbortErrs": cieIfInAbortErrs,
       "cieIfInputQueueDrops": cieIfInputQueueDrops,
       "cieIfOutputQueueDrops": cieIfOutputQueueDrops,
       "cieIfPacketDiscontinuityTime": cieIfPacketDiscontinuityTime,
       "cieIfInterfaceTable": cieIfInterfaceTable,
       "cieIfInterfaceEntry": cieIfInterfaceEntry,
       "cieIfResetCount": cieIfResetCount,
       "cieIfKeepAliveEnabled": cieIfKeepAliveEnabled,
       "cieIfStateChangeReason": cieIfStateChangeReason,
       "cieIfCarrierTransitionCount": cieIfCarrierTransitionCount,
       "cieIfInterfaceDiscontinuityTime": cieIfInterfaceDiscontinuityTime,
       "cieIfDhcpMode": cieIfDhcpMode,
       "cieIfMtu": cieIfMtu,
       "cieIfContextName": cieIfContextName,
       "cieIfOperStatusCause": cieIfOperStatusCause,
       "cieIfOperStatusCauseDescr": cieIfOperStatusCauseDescr,
       "cieIfSpeedReceive": cieIfSpeedReceive,
       "cieIfHighSpeedReceive": cieIfHighSpeedReceive,
       "cieIfOwner": cieIfOwner,
       "cieIfSharedConfig": cieIfSharedConfig,
       "cieIfSpeedGroupConfig": cieIfSpeedGroupConfig,
       "cieIfTransceiverFrequencyConfig": cieIfTransceiverFrequencyConfig,
       "cieIfFillPatternConfig": cieIfFillPatternConfig,
       "cieIfIgnoreBitErrorsConfig": cieIfIgnoreBitErrorsConfig,
       "cieIfIgnoreInterruptThresholdConfig": cieIfIgnoreInterruptThresholdConfig,
       "cieIfDuplexCfgStatus": cieIfDuplexCfgStatus,
       "cieIfDuplexDetectStatus": cieIfDuplexDetectStatus,
       "cieIfStatusListTable": cieIfStatusListTable,
       "cieIfStatusListEntry": cieIfStatusListEntry,
       "cieIfStatusListIndex": cieIfStatusListIndex,
       "cieInterfacesIndex": cieInterfacesIndex,
       "cieInterfacesOperMode": cieInterfacesOperMode,
       "cieInterfacesOperCause": cieInterfacesOperCause,
       "cieInterfaceOwnershipBitmap": cieInterfaceOwnershipBitmap,
       "cieIfVlStatsTable": cieIfVlStatsTable,
       "cieIfVlStatsEntry": cieIfVlStatsEntry,
       "cieIfNoDropVlInPkts": cieIfNoDropVlInPkts,
       "cieIfNoDropVlInOctets": cieIfNoDropVlInOctets,
       "cieIfNoDropVlOutPkts": cieIfNoDropVlOutPkts,
       "cieIfNoDropVlOutOctets": cieIfNoDropVlOutOctets,
       "cieIfDropVlInPkts": cieIfDropVlInPkts,
       "cieIfDropVlInOctets": cieIfDropVlInOctets,
       "cieIfDropVlOutPkts": cieIfDropVlOutPkts,
       "cieIfDropVlOutOctets": cieIfDropVlOutOctets,
       "ciscoIfExtSystemConfig": ciscoIfExtSystemConfig,
       "cieSystemMtu": cieSystemMtu,
       "cieLinkUpDownEnable": cieLinkUpDownEnable,
       "cieStandardLinkUpDownVarbinds": cieStandardLinkUpDownVarbinds,
       "cieIfIndexPersistence": cieIfIndexPersistence,
       "cieIfIndexPersistenceTable": cieIfIndexPersistenceTable,
       "cieIfIndexPersistenceEntry": cieIfIndexPersistenceEntry,
       "cieIfIndexPersistenceEnabled": cieIfIndexPersistenceEnabled,
       "cieIfIndexPersistenceControl": cieIfIndexPersistenceControl,
       "cieDelayedLinkUpDownNotifEnable": cieDelayedLinkUpDownNotifEnable,
       "cieDelayedLinkUpDownNotifDelay": cieDelayedLinkUpDownNotifDelay,
       "cieIfIndexGlobalPersistence": cieIfIndexGlobalPersistence,
       "cieLinkUpDownConfig": cieLinkUpDownConfig,
       "ciscoIfExtDot1qCustomEtherType": ciscoIfExtDot1qCustomEtherType,
       "cieIfDot1qCustomEtherTypeTable": cieIfDot1qCustomEtherTypeTable,
       "cieIfDot1qCustomEtherTypeEntry": cieIfDot1qCustomEtherTypeEntry,
       "cieIfDot1qCustomAdminEtherType": cieIfDot1qCustomAdminEtherType,
       "cieIfDot1qCustomOperEtherType": cieIfDot1qCustomOperEtherType,
       "ciscoIfExtUtilization": ciscoIfExtUtilization,
       "cieIfUtilTable": cieIfUtilTable,
       "cieIfUtilEntry": cieIfUtilEntry,
       "cieIfInPktRate": cieIfInPktRate,
       "cieIfInOctetRate": cieIfInOctetRate,
       "cieIfOutPktRate": cieIfOutPktRate,
       "cieIfOutOctetRate": cieIfOutOctetRate,
       "cieIfInterval": cieIfInterval,
       "ciscoIfExtDot1dBaseMapping": ciscoIfExtDot1dBaseMapping,
       "cieIfDot1dBaseMappingTable": cieIfDot1dBaseMappingTable,
       "cieIfDot1dBaseMappingEntry": cieIfDot1dBaseMappingEntry,
       "cieIfDot1dBaseMappingPort": cieIfDot1dBaseMappingPort,
       "ciscoIfExtIfNameMapping": ciscoIfExtIfNameMapping,
       "cieIfNameMappingTable": cieIfNameMappingTable,
       "cieIfNameMappingEntry": cieIfNameMappingEntry,
       "cieIfName": cieIfName,
       "cieIfIndex": cieIfIndex,
       "ciscoIfExtensionMIBConformance": ciscoIfExtensionMIBConformance,
       "ciscoIfExtensionMIBCompliances": ciscoIfExtensionMIBCompliances,
       "ciscoIfExtensionMIBCompliance": ciscoIfExtensionMIBCompliance,
       "ciscoIfExtensionMIBCompliance1": ciscoIfExtensionMIBCompliance1,
       "ciscoIfExtensionMIBCompliance2": ciscoIfExtensionMIBCompliance2,
       "ciscoIfExtensionMIBCompliance3": ciscoIfExtensionMIBCompliance3,
       "ciscoIfExtensionMIBCompliance4": ciscoIfExtensionMIBCompliance4,
       "ciscoIfExtensionMIBCompliance5": ciscoIfExtensionMIBCompliance5,
       "ciscoIfExtensionMIBCompliance6": ciscoIfExtensionMIBCompliance6,
       "ciscoIfExtensionMIBCompliance7": ciscoIfExtensionMIBCompliance7,
       "ciscoIfExtensionMIBCompliance8": ciscoIfExtensionMIBCompliance8,
       "ciscoIfExtensionMIBCompliance9": ciscoIfExtensionMIBCompliance9,
       "ciscoIfExtensionMIBCompliance10": ciscoIfExtensionMIBCompliance10,
       "ciscoIfExtensionMIBCompliance11": ciscoIfExtensionMIBCompliance11,
       "ciscoIfExtensionMIBCompliance12": ciscoIfExtensionMIBCompliance12,
       "ciscoIfExtensionMIBCompliance13": ciscoIfExtensionMIBCompliance13,
       "ciscoIfExtensionMIBCompliance14": ciscoIfExtensionMIBCompliance14,
       "ciscoIfExtensionMIBCompliance15": ciscoIfExtensionMIBCompliance15,
       "ciscoIfExtensionMIBGroups": ciscoIfExtensionMIBGroups,
       "ciscoIfExtensionTablePacketGroup": ciscoIfExtensionTablePacketGroup,
       "ciscoIfExtensionTableIntfGroup": ciscoIfExtensionTableIntfGroup,
       "ciscoIfExtensionTableIntfGroup1": ciscoIfExtensionTableIntfGroup1,
       "ciscoIfExtensionSystemGroup": ciscoIfExtensionSystemGroup,
       "ciscoIfExtDot1qEtherTypeGroup": ciscoIfExtDot1qEtherTypeGroup,
       "ciscoIfExtUtilizationGroup": ciscoIfExtUtilizationGroup,
       "ciscoIfExtDot1dBaseMappingGroup": ciscoIfExtDot1dBaseMappingGroup,
       "ciscoIfExtIfNameMappingGroup": ciscoIfExtIfNameMappingGroup,
       "ciscoIfExtensionTableIntfGroup2": ciscoIfExtensionTableIntfGroup2,
       "cieIfStatusListGroup": cieIfStatusListGroup,
       "cieLinkUpDownNotifEnableGroup": cieLinkUpDownNotifEnableGroup,
       "cieLinkUpDownNotifGroup": cieLinkUpDownNotifGroup,
       "ciscoIfExtensionAsymmetricalSpeedGroup": ciscoIfExtensionAsymmetricalSpeedGroup,
       "ciscoIfExtUtilIntervalGroup": ciscoIfExtUtilIntervalGroup,
       "cieIfIndexPersistenceGroup": cieIfIndexPersistenceGroup,
       "cieDelayedLinkUpDownNotifNotifEnableGroup": cieDelayedLinkUpDownNotifNotifEnableGroup,
       "cieDelayedLinkUpDownNotifNotifGroup": cieDelayedLinkUpDownNotifNotifGroup,
       "cieIfIndexPersistenceControlGroup": cieIfIndexPersistenceControlGroup,
       "ciscoIfExtensionTableIntfGroup3": ciscoIfExtensionTableIntfGroup3,
       "cieIfStatusListGroupSup1": cieIfStatusListGroupSup1,
       "cieIfVlStatsGroup": cieIfVlStatsGroup,
       "ciscoIfExtensionTableIntfGroup3SupR01": ciscoIfExtensionTableIntfGroup3SupR01,
       "cieLinkUpDownNotifConfigGroup": cieLinkUpDownNotifConfigGroup,
       "ciscoIfExtensionTableIntfGroup3SupR02": ciscoIfExtensionTableIntfGroup3SupR02}
)
