# SNMP MIB module (CISCO-WPAN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WPAN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:22:42 2026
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

(ifIndex,
 ifName) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex",
    "ifName")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoWpanMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 819)
)
if mibBuilder.loadTexts:
    ciscoWpanMIB.setRevisions(
        ("2013-11-19 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWpanMIB.setLastUpdated("201806130000Z")
if mibBuilder.loadTexts:
    ciscoWpanMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWpanMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cgr@cisco.com")
if mibBuilder.loadTexts:
    ciscoWpanMIB.setDescription("This MIB module defines management objects for configuration and monitoring of Wireless Personal Area Network (WPAN). Personal Area Network (PAN) is a network for interconnecting devices centered on an individual person's workspace. A Wireless Personal Area Network (WPAN) is a PAN in which the connections are wireless. WPAN is based on the standard IEEE 802.15.4. *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** PAN - Personal Area Network RPL - IPv6 Routing Protocol for Low power and Lossy networks WPAN - Wireless Personal Area Network")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWpanMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoWpanMIBNotifs = _CiscoWpanMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 0)
)
_CiscoWpanMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWpanMIBObjects = _CiscoWpanMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1)
)
_CiscoWpanConfig_ObjectIdentity = ObjectIdentity
ciscoWpanConfig = _CiscoWpanConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1)
)
_CwpanInterfaceTable_Object = MibTable
cwpanInterfaceTable = _CwpanInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwpanInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cwpanInterfaceTable.setDescription("This table contains a list of the WPAN interfaces on this device.")
_CwpanInterfaceEntry_Object = MibTableRow
cwpanInterfaceEntry = _CwpanInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1)
)
cwpanInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwpanInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwpanInterfaceEntry.setDescription("An entry containing the management information for a particular WPAN interface. An entry is created when a WPAN interface has been added to ifTable. An entry is deleted when a WPAN interface has been removed from ifTable.")


class _CwpanIfServiceStatus_Type(Integer32):
    """Custom type cwpanIfServiceStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("start", 1),
          ("stop", 2))
    )


_CwpanIfServiceStatus_Type.__name__ = "Integer32"
_CwpanIfServiceStatus_Object = MibTableColumn
cwpanIfServiceStatus = _CwpanIfServiceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1, 1),
    _CwpanIfServiceStatus_Type()
)
cwpanIfServiceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwpanIfServiceStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwpanIfServiceStatus.setDescription("This object indicates the status of WPAN service associated with this given interface. start (1) - WPAN service start stop (2) - WPAN service stop")


class _CwpanIfServiceStatusReason_Type(Integer32):
    """Custom type cwpanIfServiceStatusReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("powerDown", 2),
          ("powerUp", 3),
          ("moduleRemove", 4),
          ("moduleReload", 5),
          ("driverStop", 6),
          ("driverStart", 7),
          ("firmwareUpgrade", 8),
          ("firmwareReset", 9),
          ("watchDog", 10))
    )


_CwpanIfServiceStatusReason_Type.__name__ = "Integer32"
_CwpanIfServiceStatusReason_Object = MibTableColumn
cwpanIfServiceStatusReason = _CwpanIfServiceStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1, 2),
    _CwpanIfServiceStatusReason_Type()
)
cwpanIfServiceStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwpanIfServiceStatusReason.setStatus("current")
if mibBuilder.loadTexts:
    cwpanIfServiceStatusReason.setDescription("This object indicates the reason of the last state change of the WPAN service associated with this given interface. unknown (1) - unknown powerDown (2) - power down WPAN module powerUp (3) - power up WPAN module moduleRemove (4) - module removed moduleReload (5) - power cycle WPAN module driverStop (6) - driver stop driverStart (7) - driver start firmwareUpgrade (8) - firmware upgrade firmwareReset (9) - firmware reset watchDog (10) - watchdog triggered")


class _CwpanIfRplTableResetReason_Type(Integer32):
    """Custom type cwpanIfRplTableResetReason based on Integer32"""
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
        *(("unknown", 1),
          ("manuallyClear", 2),
          ("configChange", 3),
          ("interfaceDown", 4),
          ("timeout", 5),
          ("serviceStop", 6))
    )


_CwpanIfRplTableResetReason_Type.__name__ = "Integer32"
_CwpanIfRplTableResetReason_Object = MibTableColumn
cwpanIfRplTableResetReason = _CwpanIfRplTableResetReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1, 3),
    _CwpanIfRplTableResetReason_Type()
)
cwpanIfRplTableResetReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwpanIfRplTableResetReason.setStatus("current")
if mibBuilder.loadTexts:
    cwpanIfRplTableResetReason.setDescription("This object indicates the last reset reason of the WPAN RPL table associated with this given interface. unknown (1) - unknown manuallyClear (2) - RPL table was manually cleared configChange (3) - WPAN configuration changed interfaceDown (4) - WPAN interface was down timeout (5) - RPL table has not been updated for a long time serviceStop (6) - WPAN service has stopped")
_CwpanIfRplTableNodes_Type = Unsigned32
_CwpanIfRplTableNodes_Object = MibTableColumn
cwpanIfRplTableNodes = _CwpanIfRplTableNodes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1, 4),
    _CwpanIfRplTableNodes_Type()
)
cwpanIfRplTableNodes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwpanIfRplTableNodes.setStatus("current")
if mibBuilder.loadTexts:
    cwpanIfRplTableNodes.setDescription("This object indicates the total number of entries in the WPAN RPL table for this given interface.")
_CwpanIfRplTableMajorThreshNodes_Type = Unsigned32
_CwpanIfRplTableMajorThreshNodes_Object = MibTableColumn
cwpanIfRplTableMajorThreshNodes = _CwpanIfRplTableMajorThreshNodes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1, 5),
    _CwpanIfRplTableMajorThreshNodes_Type()
)
cwpanIfRplTableMajorThreshNodes.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwpanIfRplTableMajorThreshNodes.setStatus("current")
if mibBuilder.loadTexts:
    cwpanIfRplTableMajorThreshNodes.setDescription("This object specifies the major node threshold for the WPAN RPL table. When the value of the corresponding instance of cwpanIfRplTableNodes is greater than this value, a cwpanRisingIfRplTblMajorThreshNodesNotif notification will be generated. After a cwpanRisingIfRplTblMajorThreshNodesNotif is generated, another such notification will not be generated if the value of the corresponding instance of cwpanIfRplTableNodes stays above this value. When the value of the corresponding instance of cwpanIfRplTableNodes becomes less than or equal to this value after a cwpanRisingIfRplTblMajorThreshNodesNotif notification is generated, a cwpanFallingIfRplTblMajorThreshNodesNotif notification will be generated. After a cwpanFallingIfRplTblMajorThreshNodesNotif is generated, another such notification will not be generated if the value of the corresponding instance of cwpanIfRplTableNodes does not exceed this value.")
_CwpanIfRplTableMinorThreshNodes_Type = Unsigned32
_CwpanIfRplTableMinorThreshNodes_Object = MibTableColumn
cwpanIfRplTableMinorThreshNodes = _CwpanIfRplTableMinorThreshNodes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1, 6),
    _CwpanIfRplTableMinorThreshNodes_Type()
)
cwpanIfRplTableMinorThreshNodes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwpanIfRplTableMinorThreshNodes.setStatus("current")
if mibBuilder.loadTexts:
    cwpanIfRplTableMinorThreshNodes.setDescription("This object specifies the threshold for the RPL table nodes. When the value of the corresponding instance of cwpanIfRplTableNodes is greater than this threshold, a cwpanRisingIfRplTblMinorThreshNodesNotif notification will be generated. After a cwpanRisingIfRplTblMinorThreshNodesNotif is generated, another such notification will not be generated if the value of the corresponding instance of cwpanIfRplTableNodes stays above this threshold. When the value of the corresponding instance of cwpanIfRplTableNodes becomes less than or equal to this threshold after a cwpanRisingIfRplTblMinorThreshNodesNotif notification is generated, a cwpanFallingIfRplTblMinorThreshNodesNotif notification will be generated. After a cwpanFallingIfRplTblMinorThreshNodesNotif is generated, another such notification will not be generated if the value of the corresponding instance of cwpanIfRplTableNodes does not exceed this threshold.")


class _CwpanIfHAState_Type(Integer32):
    """Custom type cwpanIfHAState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("active", 2),
          ("standby", 3))
    )


_CwpanIfHAState_Type.__name__ = "Integer32"
_CwpanIfHAState_Object = MibTableColumn
cwpanIfHAState = _CwpanIfHAState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1, 7),
    _CwpanIfHAState_Type()
)
cwpanIfHAState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwpanIfHAState.setStatus("current")
if mibBuilder.loadTexts:
    cwpanIfHAState.setDescription("This object indicates the WPAN HA state associated with this given interface. 1 - disabled 2 - active 3 - standby")


class _CwpanIfHAFailureCode_Type(Integer32):
    """Custom type cwpanIfHAFailureCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4,
              8,
              16,
              32,
              64,
              128,
              256,
              512,
              1024,
              2048,
              4096,
              8192,
              16384,
              32768)
        )
    )
    namedValues = NamedValues(
        *(("registrationFailed", 1),
          ("sessionMismatch", 2),
          ("modeMismatch", 4),
          ("processEnableFail", 8),
          ("modeSetFail", 16),
          ("eui64SetFail", 32),
          ("eui64GetFail", 64),
          ("beaconVersionSetFail", 128),
          ("rplVersionSetFail", 256),
          ("neighbourSetFail", 512),
          ("sockCloseFail", 1024),
          ("peerConnectionFail", 2048),
          ("invalidEvent", 4096),
          ("prefixUpdateFail", 8192),
          ("standbyNotReady", 16384),
          ("configMismatch", 32768))
    )


_CwpanIfHAFailureCode_Type.__name__ = "Integer32"
_CwpanIfHAFailureCode_Object = MibTableColumn
cwpanIfHAFailureCode = _CwpanIfHAFailureCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1, 8),
    _CwpanIfHAFailureCode_Type()
)
cwpanIfHAFailureCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwpanIfHAFailureCode.setStatus("current")
if mibBuilder.loadTexts:
    cwpanIfHAFailureCode.setDescription("This object indicates the last failure code for the WPAN HA associated with this given interface. registrationFailed(1), sessionMismatch(2), modeMismatch(4), processEnableFail(8), modeSetFail(16), eui64SetFail(32), eui64GetFail(64), beaconVersionSetFail(128), rplVersionSetFail(256), neighbourSetFail(512), sockCloseFail(1024), peerConnectionFail(2048), invalidEvent(4096), prefixUpdateFail(8192), standbyNotReady(16384), configMismatch(32768)")


class _CwpanIfHAStateChangeReason_Type(Integer32):
    """Custom type cwpanIfHAStateChangeReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("invalid", 1),
          ("automatic", 2),
          ("manual", 3))
    )


_CwpanIfHAStateChangeReason_Type.__name__ = "Integer32"
_CwpanIfHAStateChangeReason_Object = MibTableColumn
cwpanIfHAStateChangeReason = _CwpanIfHAStateChangeReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1, 9),
    _CwpanIfHAStateChangeReason_Type()
)
cwpanIfHAStateChangeReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwpanIfHAStateChangeReason.setStatus("current")
if mibBuilder.loadTexts:
    cwpanIfHAStateChangeReason.setDescription("This object indicates the WPAN HA state change reason associated with this given interface. 1 - invalid 2 - automatic 3 - manual")


class _CwpanIfHAStandbyReady_Type(Integer32):
    """Custom type cwpanIfHAStandbyReady based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("true", 1),
          ("false", 2))
    )


_CwpanIfHAStandbyReady_Type.__name__ = "Integer32"
_CwpanIfHAStandbyReady_Object = MibTableColumn
cwpanIfHAStandbyReady = _CwpanIfHAStandbyReady_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 1, 1, 10),
    _CwpanIfHAStandbyReady_Type()
)
cwpanIfHAStandbyReady.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwpanIfHAStandbyReady.setStatus("current")
if mibBuilder.loadTexts:
    cwpanIfHAStandbyReady.setDescription("This object indicates the standby is ready. 1 - true 2 - false")
_CwpanNotificationEnable_Type = TruthValue
_CwpanNotificationEnable_Object = MibScalar
cwpanNotificationEnable = _CwpanNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 1, 1, 2),
    _CwpanNotificationEnable_Type()
)
cwpanNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwpanNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    cwpanNotificationEnable.setDescription("This object specifies whether the system generates the following notifications: cwpanServiceStatusChangeNotif cwpanRplTableResetNotif cwpanRisingIfRplTblMinorThreshNodesNotif cwpanFallingIfRplTblMinorThreshNodesNotif cwpanRisingIfRplTblMajorThreshNodesNotif cwpanFallingIfRplTblMajorThreshNodesNotif A value of 'false' will prevent any of the above notifications from being generated by this system.")
_CiscoWpanMIBConform_ObjectIdentity = ObjectIdentity
ciscoWpanMIBConform = _CiscoWpanMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 2)
)
_CiscoWpanMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWpanMIBCompliances = _CiscoWpanMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 2, 1)
)
_CiscoWpanMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWpanMIBGroups = _CiscoWpanMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 2, 2)
)

# Managed Objects groups

cwpanInterfaceInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 2, 2, 1)
)
cwpanInterfaceInfoGroup.setObjects(
      *(("CISCO-WPAN-MIB", "cwpanIfServiceStatus"),
        ("CISCO-WPAN-MIB", "cwpanIfServiceStatusReason"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableResetReason"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableNodes"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableMajorThreshNodes"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableMinorThreshNodes"),
        ("CISCO-WPAN-MIB", "cwpanIfHAState"),
        ("CISCO-WPAN-MIB", "cwpanIfHAFailureCode"),
        ("CISCO-WPAN-MIB", "cwpanNotificationEnable"),
        ("CISCO-WPAN-MIB", "cwpanIfHAStateChangeReason"),
        ("CISCO-WPAN-MIB", "cwpanIfHAStandbyReady"))
)
if mibBuilder.loadTexts:
    cwpanInterfaceInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwpanInterfaceInfoGroup.setDescription("A collection of objects providing the WPAN interface management information on the device.")

cwpanNotificationControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 2, 2, 2)
)
cwpanNotificationControlGroup.setObjects(
    ("CISCO-WPAN-MIB", "cwpanNotificationEnable")
)
if mibBuilder.loadTexts:
    cwpanNotificationControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwpanNotificationControlGroup.setDescription("A collection of objects providing control of WPAN interface related notifications.")


# Notification objects

cwpanServiceStatusChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 0, 1)
)
cwpanServiceStatusChangeNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-WPAN-MIB", "cwpanIfServiceStatusReason"))
)
if mibBuilder.loadTexts:
    cwpanServiceStatusChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwpanServiceStatusChangeNotif.setDescription("This notification is generated if the WPAN service status has been changed.")

cwpanRplTableResetNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 0, 2)
)
cwpanRplTableResetNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableResetReason"))
)
if mibBuilder.loadTexts:
    cwpanRplTableResetNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwpanRplTableResetNotif.setDescription("This notification is generated if a WPAN RPL table has been reset.")

cwpanRisingIfRplTblMinorThreshNodesNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 0, 3)
)
cwpanRisingIfRplTblMinorThreshNodesNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableNodes"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableMinorThreshNodes"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableMajorThreshNodes"))
)
if mibBuilder.loadTexts:
    cwpanRisingIfRplTblMinorThreshNodesNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwpanRisingIfRplTblMinorThreshNodesNotif.setDescription("This notification is generated if the number of nodes in the RPL table is greater than the threshold in cwpanIfRplTableMinorThreshNodes.")

cwpanFallingIfRplTblMinorThreshNodesNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 0, 4)
)
cwpanFallingIfRplTblMinorThreshNodesNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableNodes"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableMinorThreshNodes"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableMajorThreshNodes"))
)
if mibBuilder.loadTexts:
    cwpanFallingIfRplTblMinorThreshNodesNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwpanFallingIfRplTblMinorThreshNodesNotif.setDescription("This notification is generated if the number of nodes in a RPL table become less than or equal to the cwpanIfRplTableMinorThreshNodes value after a cwpanRisingIfRplTblMinorThreshNodesNotif notification is generated.")

cwpanRisingIfRplTblMajorThreshNodesNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 0, 5)
)
cwpanRisingIfRplTblMajorThreshNodesNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableNodes"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableMajorThreshNodes"))
)
if mibBuilder.loadTexts:
    cwpanRisingIfRplTblMajorThreshNodesNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwpanRisingIfRplTblMajorThreshNodesNotif.setDescription("This notification is generated if the number of nodes in a RPL table is greater than the value of cwpanIfRplTableMajorThreshNodes.")

cwpanFallingIfRplTblMajorThreshNodesNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 0, 6)
)
cwpanFallingIfRplTblMajorThreshNodesNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableNodes"),
        ("CISCO-WPAN-MIB", "cwpanIfRplTableMajorThreshNodes"))
)
if mibBuilder.loadTexts:
    cwpanFallingIfRplTblMajorThreshNodesNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwpanFallingIfRplTblMajorThreshNodesNotif.setDescription("This notification is generated when the number of nodes in a RPL table become less than cwpanIfRplTableMajorThreshNodes value after a cwpanRisingIfRplTblMajorThreshNodesNotif notification is generated.")

cwpanHAStateChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 0, 7)
)
cwpanHAStateChangeNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-WPAN-MIB", "cwpanIfHAStandbyReady"),
        ("CISCO-WPAN-MIB", "cwpanIfHAStateChangeReason"),
        ("CISCO-WPAN-MIB", "cwpanIfHAState"))
)
if mibBuilder.loadTexts:
    cwpanHAStateChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwpanHAStateChangeNotif.setDescription("This notification is generated when WPAN HA state change.")

cwpanHAFailureNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 0, 8)
)
cwpanHAFailureNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-WPAN-MIB", "cwpanIfHAFailureCode"))
)
if mibBuilder.loadTexts:
    cwpanHAFailureNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwpanHAFailureNotif.setDescription("This notification is generated when there is a failure in WPAN HA module.")


# Notifications groups

cwpanNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 2, 2, 3)
)
cwpanNotificationGroup.setObjects(
      *(("CISCO-WPAN-MIB", "cwpanServiceStatusChangeNotif"),
        ("CISCO-WPAN-MIB", "cwpanRplTableResetNotif"),
        ("CISCO-WPAN-MIB", "cwpanRisingIfRplTblMinorThreshNodesNotif"),
        ("CISCO-WPAN-MIB", "cwpanFallingIfRplTblMinorThreshNodesNotif"),
        ("CISCO-WPAN-MIB", "cwpanRisingIfRplTblMajorThreshNodesNotif"),
        ("CISCO-WPAN-MIB", "cwpanFallingIfRplTblMajorThreshNodesNotif"),
        ("CISCO-WPAN-MIB", "cwpanHAStateChangeNotif"),
        ("CISCO-WPAN-MIB", "cwpanHAFailureNotif"))
)
if mibBuilder.loadTexts:
    cwpanNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwpanNotificationGroup.setDescription("A collection of notifications for WPAN service and WPAN RPL table.")


# Agent capabilities


# Module compliance

ciscoWpanMIBModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 819, 2, 1, 1)
)
ciscoWpanMIBModuleCompliance.setObjects(
      *(("CISCO-WPAN-MIB", "cwpanInterfaceInfoGroup"),
        ("CISCO-WPAN-MIB", "cwpanNotificationControlGroup"),
        ("CISCO-WPAN-MIB", "cwpanNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoWpanMIBModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWpanMIBModuleCompliance.setDescription("The compliance statement for entities which implement the WPAN interface.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WPAN-MIB",
    **{"ciscoWpanMIB": ciscoWpanMIB,
       "ciscoWpanMIBNotifs": ciscoWpanMIBNotifs,
       "cwpanServiceStatusChangeNotif": cwpanServiceStatusChangeNotif,
       "cwpanRplTableResetNotif": cwpanRplTableResetNotif,
       "cwpanRisingIfRplTblMinorThreshNodesNotif": cwpanRisingIfRplTblMinorThreshNodesNotif,
       "cwpanFallingIfRplTblMinorThreshNodesNotif": cwpanFallingIfRplTblMinorThreshNodesNotif,
       "cwpanRisingIfRplTblMajorThreshNodesNotif": cwpanRisingIfRplTblMajorThreshNodesNotif,
       "cwpanFallingIfRplTblMajorThreshNodesNotif": cwpanFallingIfRplTblMajorThreshNodesNotif,
       "cwpanHAStateChangeNotif": cwpanHAStateChangeNotif,
       "cwpanHAFailureNotif": cwpanHAFailureNotif,
       "ciscoWpanMIBObjects": ciscoWpanMIBObjects,
       "ciscoWpanConfig": ciscoWpanConfig,
       "cwpanInterfaceTable": cwpanInterfaceTable,
       "cwpanInterfaceEntry": cwpanInterfaceEntry,
       "cwpanIfServiceStatus": cwpanIfServiceStatus,
       "cwpanIfServiceStatusReason": cwpanIfServiceStatusReason,
       "cwpanIfRplTableResetReason": cwpanIfRplTableResetReason,
       "cwpanIfRplTableNodes": cwpanIfRplTableNodes,
       "cwpanIfRplTableMajorThreshNodes": cwpanIfRplTableMajorThreshNodes,
       "cwpanIfRplTableMinorThreshNodes": cwpanIfRplTableMinorThreshNodes,
       "cwpanIfHAState": cwpanIfHAState,
       "cwpanIfHAFailureCode": cwpanIfHAFailureCode,
       "cwpanIfHAStateChangeReason": cwpanIfHAStateChangeReason,
       "cwpanIfHAStandbyReady": cwpanIfHAStandbyReady,
       "cwpanNotificationEnable": cwpanNotificationEnable,
       "ciscoWpanMIBConform": ciscoWpanMIBConform,
       "ciscoWpanMIBCompliances": ciscoWpanMIBCompliances,
       "ciscoWpanMIBModuleCompliance": ciscoWpanMIBModuleCompliance,
       "ciscoWpanMIBGroups": ciscoWpanMIBGroups,
       "cwpanInterfaceInfoGroup": cwpanInterfaceInfoGroup,
       "cwpanNotificationControlGroup": cwpanNotificationControlGroup,
       "cwpanNotificationGroup": cwpanNotificationGroup}
)
