# SNMP MIB module (CISCO-MODEM-MGMT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MODEM-MGMT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:51:40 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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

ciscoModemMgmtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47)
)
if mibBuilder.loadTexts:
    ciscoModemMgmtMIB.setRevisions(
        ("2005-12-06 00:00",
         "2001-12-01 12:00",
         "2001-10-01 12:00",
         "2000-04-01 00:00",
         "1998-12-16 00:00",
         "1998-06-18 00:00",
         "1997-12-22 00:00",
         "1997-10-13 00:00",
         "1997-07-18 00:00",
         "1998-03-09 00:00",
         "1997-12-16 00:00",
         "1997-05-01 00:00",
         "1997-04-29 00:00",
         "1997-06-11 00:00",
         "1997-03-21 00:00",
         "1997-03-17 00:00",
         "1996-01-11 00:00")
    )
if mibBuilder.loadTexts:
    ciscoModemMgmtMIB.setLastUpdated("200512060000Z")
if mibBuilder.loadTexts:
    ciscoModemMgmtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoModemMgmtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoModemMgmtMIB.setDescription("This MIB module provides modem call related data for tracking the progress and status of a call.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoModemMgmtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoModemMgmtMIBObjects = _CiscoModemMgmtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1)
)
_CmSystemInfo_ObjectIdentity = ObjectIdentity
cmSystemInfo = _CmSystemInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1)
)
_CmSystemInstalledModem_Type = Gauge32
_CmSystemInstalledModem_Object = MibScalar
cmSystemInstalledModem = _CmSystemInstalledModem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1, 1),
    _CmSystemInstalledModem_Type()
)
cmSystemInstalledModem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmSystemInstalledModem.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemInstalledModem.setUnits("modems")
if mibBuilder.loadTexts:
    cmSystemInstalledModem.setDescription("The actual number of modems that are currently installed within this system.")
_CmSystemConfiguredGroup_Type = Gauge32
_CmSystemConfiguredGroup_Object = MibScalar
cmSystemConfiguredGroup = _CmSystemConfiguredGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1, 2),
    _CmSystemConfiguredGroup_Type()
)
cmSystemConfiguredGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmSystemConfiguredGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemConfiguredGroup.setDescription("The actual number of modem groups that are currently configured within this system. Maximum value for this object is cmSystemInstalledModem.")


class _CmSystemWatchdogTime_Type(Integer32):
    """Custom type cmSystemWatchdogTime based on Integer32"""
    defaultValue = 6


_CmSystemWatchdogTime_Type.__name__ = "Integer32"
_CmSystemWatchdogTime_Object = MibScalar
cmSystemWatchdogTime = _CmSystemWatchdogTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1, 3),
    _CmSystemWatchdogTime_Type()
)
cmSystemWatchdogTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmSystemWatchdogTime.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemWatchdogTime.setUnits("minutes")
if mibBuilder.loadTexts:
    cmSystemWatchdogTime.setDescription("A passive software watchdog timer value will be used to recover a modem which enters into an unexpected state and hangs. When this watch dog timer times out, the modem associated Call Processing state will be set back to IDLE, all related TDM paths will be restored to default configurations, and all of call processing related actions will stop for the modem.")


class _CmSystemStatusPollTime_Type(Integer32):
    """Custom type cmSystemStatusPollTime based on Integer32"""
    defaultValue = 12

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 120),
    )


_CmSystemStatusPollTime_Type.__name__ = "Integer32"
_CmSystemStatusPollTime_Object = MibScalar
cmSystemStatusPollTime = _CmSystemStatusPollTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1, 4),
    _CmSystemStatusPollTime_Type()
)
cmSystemStatusPollTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmSystemStatusPollTime.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemStatusPollTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmSystemStatusPollTime.setDescription("The ideal time interval between modem status polling via the out of band management port.")


class _CmSystemMaxRetries_Type(Integer32):
    """Custom type cmSystemMaxRetries based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CmSystemMaxRetries_Type.__name__ = "Integer32"
_CmSystemMaxRetries_Object = MibScalar
cmSystemMaxRetries = _CmSystemMaxRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1, 5),
    _CmSystemMaxRetries_Type()
)
cmSystemMaxRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmSystemMaxRetries.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemMaxRetries.setDescription("A reply event is expected to be received for every message sent to the modem through the out of band management port. If an expected reply event is not received, the message will be sent to the modem again. This object specifies the maximum number of retries that should be executed.")
_CmSystemModemsInUse_Type = Gauge32
_CmSystemModemsInUse_Object = MibScalar
cmSystemModemsInUse = _CmSystemModemsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1, 6),
    _CmSystemModemsInUse_Type()
)
cmSystemModemsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmSystemModemsInUse.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemModemsInUse.setDescription("The number of modems in the system that are in the following states: connected, offHook, loopback, or downloadFirmware.")
_CmSystemModemsAvailable_Type = Gauge32
_CmSystemModemsAvailable_Object = MibScalar
cmSystemModemsAvailable = _CmSystemModemsAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1, 7),
    _CmSystemModemsAvailable_Type()
)
cmSystemModemsAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmSystemModemsAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemModemsAvailable.setDescription("The number of modems in the system that are onHook. That is, they are ready to accept a call.")
_CmSystemModemsUnavailable_Type = Gauge32
_CmSystemModemsUnavailable_Object = MibScalar
cmSystemModemsUnavailable = _CmSystemModemsUnavailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1, 8),
    _CmSystemModemsUnavailable_Type()
)
cmSystemModemsUnavailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmSystemModemsUnavailable.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemModemsUnavailable.setDescription("The number of modems in the system that cannot accept calls. They are in a state other than onHook.")
_CmSystemModemsOffline_Type = Gauge32
_CmSystemModemsOffline_Object = MibScalar
cmSystemModemsOffline = _CmSystemModemsOffline_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1, 9),
    _CmSystemModemsOffline_Type()
)
cmSystemModemsOffline.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmSystemModemsOffline.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemModemsOffline.setDescription("The number of modems in the system, which have been held administratively offline")
_CmSystemModemsDead_Type = Gauge32
_CmSystemModemsDead_Object = MibScalar
cmSystemModemsDead = _CmSystemModemsDead_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 1, 10),
    _CmSystemModemsDead_Type()
)
cmSystemModemsDead.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmSystemModemsDead.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemModemsDead.setDescription("The number of modems in the system with the state bad or downloadFirmwareFailed.")
_CmGroupInfo_ObjectIdentity = ObjectIdentity
cmGroupInfo = _CmGroupInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 2)
)
_CmGroupTable_Object = MibTable
cmGroupTable = _CmGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cmGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cmGroupTable.setDescription("Table of descriptive and status information about the groups of modems.")
_CmGroupEntry_Object = MibTableRow
cmGroupEntry = _CmGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 2, 1, 1)
)
cmGroupEntry.setIndexNames(
    (0, "CISCO-MODEM-MGMT-MIB", "cmGroupIndex"),
)
if mibBuilder.loadTexts:
    cmGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmGroupEntry.setDescription("An entry in the table, containing information about a single group of modems.")
_CmGroupIndex_Type = Unsigned32
_CmGroupIndex_Object = MibTableColumn
cmGroupIndex = _CmGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 2, 1, 1, 1),
    _CmGroupIndex_Type()
)
cmGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmGroupIndex.setDescription("This object identifies the group containing the modems for which this entry contains information.")
_CmGroupTotalDevices_Type = Integer32
_CmGroupTotalDevices_Object = MibTableColumn
cmGroupTotalDevices = _CmGroupTotalDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 2, 1, 1, 2),
    _CmGroupTotalDevices_Type()
)
cmGroupTotalDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmGroupTotalDevices.setStatus("current")
if mibBuilder.loadTexts:
    cmGroupTotalDevices.setDescription("The total number of modem devices which are configured in the group.")
_CmGroupMemberTable_Object = MibTable
cmGroupMemberTable = _CmGroupMemberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cmGroupMemberTable.setStatus("current")
if mibBuilder.loadTexts:
    cmGroupMemberTable.setDescription("Table of information about the modem members in modem groups.")
_CmGroupMemberEntry_Object = MibTableRow
cmGroupMemberEntry = _CmGroupMemberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 2, 2, 1)
)
cmGroupMemberEntry.setIndexNames(
    (0, "CISCO-MODEM-MGMT-MIB", "cmGroupIndex"),
    (0, "CISCO-MODEM-MGMT-MIB", "cmSlotIndex"),
    (0, "CISCO-MODEM-MGMT-MIB", "cmPortIndex"),
)
if mibBuilder.loadTexts:
    cmGroupMemberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmGroupMemberEntry.setDescription("An entry in the table, containing information about modem members in a group. The modem groups are currently created when an associated Async interface groups are configured via CLI command 'interface group-async' and not via SNMP.")
_CmSlotIndex_Type = Unsigned32
_CmSlotIndex_Object = MibTableColumn
cmSlotIndex = _CmSlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 2, 2, 1, 1),
    _CmSlotIndex_Type()
)
cmSlotIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmSlotIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmSlotIndex.setDescription("The modem feature card slot number in the group.")
_CmPortIndex_Type = Unsigned32
_CmPortIndex_Object = MibTableColumn
cmPortIndex = _CmPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 2, 2, 1, 2),
    _CmPortIndex_Type()
)
cmPortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmPortIndex.setDescription("The modem port number of a modem feature card in the group.")
_CmLineInfo_ObjectIdentity = ObjectIdentity
cmLineInfo = _CmLineInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3)
)
_CmLineStatusTable_Object = MibTable
cmLineStatusTable = _CmLineStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cmLineStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cmLineStatusTable.setDescription("A collection of objects that describe the status of the modem.")
_CmLineStatusEntry_Object = MibTableRow
cmLineStatusEntry = _CmLineStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1)
)
cmLineStatusEntry.setIndexNames(
    (0, "CISCO-MODEM-MGMT-MIB", "cmSlotIndex"),
    (0, "CISCO-MODEM-MGMT-MIB", "cmPortIndex"),
)
if mibBuilder.loadTexts:
    cmLineStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmLineStatusEntry.setDescription("An entry in the table, containing status information about a single modem.")
_CmInterface_Type = InterfaceIndex
_CmInterface_Object = MibTableColumn
cmInterface = _CmInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 1),
    _CmInterface_Type()
)
cmInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmInterface.setStatus("current")
if mibBuilder.loadTexts:
    cmInterface.setDescription("The interface that this modem is connected.")
_CmGroup_Type = Integer32
_CmGroup_Object = MibTableColumn
cmGroup = _CmGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 2),
    _CmGroup_Type()
)
cmGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmGroup.setDescription("The modem group number that the modem may be in.")


class _CmManufacturerID_Type(DisplayString):
    """Custom type cmManufacturerID based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 79),
    )


_CmManufacturerID_Type.__name__ = "DisplayString"
_CmManufacturerID_Object = MibTableColumn
cmManufacturerID = _CmManufacturerID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 3),
    _CmManufacturerID_Type()
)
cmManufacturerID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmManufacturerID.setStatus("current")
if mibBuilder.loadTexts:
    cmManufacturerID.setDescription("A textual description to identify the modem, including the manufacturer's name and type of modem.")


class _CmProductDetails_Type(DisplayString):
    """Custom type cmProductDetails based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 79),
    )


_CmProductDetails_Type.__name__ = "DisplayString"
_CmProductDetails_Object = MibTableColumn
cmProductDetails = _CmProductDetails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 4),
    _CmProductDetails_Type()
)
cmProductDetails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmProductDetails.setStatus("current")
if mibBuilder.loadTexts:
    cmProductDetails.setDescription("A textual description of the modem, including hardware revision number, firmware revision number, feature set and optionally, its serial number.")
_CmManageable_Type = TruthValue
_CmManageable_Object = MibTableColumn
cmManageable = _CmManageable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 5),
    _CmManageable_Type()
)
cmManageable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmManageable.setStatus("current")
if mibBuilder.loadTexts:
    cmManageable.setDescription("The Manageable modem allows to be accessed through the out of band management port in which the modem statistic data can be retrieved, and the Direct Connect session can be used to provide the test and debugging ability. This object specifies whether this modem is a Manageable modem.")


class _CmState_Type(Integer32):
    """Custom type cmState based on Integer32"""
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
          ("onHook", 2),
          ("offHook", 3),
          ("connected", 4),
          ("busiedOut", 5),
          ("disabled", 6),
          ("bad", 7),
          ("loopback", 8),
          ("downloadFirmware", 9),
          ("downloadFirmwareFailed", 10))
    )


_CmState_Type.__name__ = "Integer32"
_CmState_Object = MibTableColumn
cmState = _CmState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 6),
    _CmState_Type()
)
cmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmState.setStatus("current")
if mibBuilder.loadTexts:
    cmState.setDescription("Indicates the current state of modem. The meaning of each state code is explained below: unknown: the current state of the modem is unknown. onHook: the condition similar to hanging up a telephone receiver. The call cannot enter a connected state when the modem is onHook. offHook: The condition similar to picking up a telephone receiver to dial or answer a call. connected: The modem is in a state when it can transmit or receive data over the communications line. busiedOut: The modem is busied out (i.e. taken out of service) and cannot make outgoing calls or receive incoming calls. disabled: The modem is in a reset state and non-functional. This state can be set and clear via cmHoldReset. bad: The modem is suspected or proven to be bad. The operator can take the modem out of service and mark the modem as 'bad' via cmBad. loopback: The modem is in a state where it is currently running back-to-back loopback testing. downloadFirmware: The modem is in a state where it is currently downloading the firmware. downloadFirmwareFailed: The modem is not operational because the downloading of firmware to it has failed.")


class _CmCallDirection_Type(Integer32):
    """Custom type cmCallDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("incoming", 1),
          ("outgoing", 2),
          ("none", 3))
    )


_CmCallDirection_Type.__name__ = "Integer32"
_CmCallDirection_Object = MibTableColumn
cmCallDirection = _CmCallDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 7),
    _CmCallDirection_Type()
)
cmCallDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmCallDirection.setStatus("current")
if mibBuilder.loadTexts:
    cmCallDirection.setDescription("The modem can be used either as an incoming call or outgoing call. This object specifies the direction of the current or previous call.")


class _CmDisconnectReason_Type(Integer32):
    """Custom type cmDisconnectReason based on Integer32"""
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
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              50,
              51,
              52,
              53,
              54,
              55,
              56,
              57,
              58,
              59,
              60,
              61,
              62,
              63,
              64,
              65,
              66,
              67,
              68,
              69,
              70,
              71,
              72,
              73,
              74,
              75,
              76,
              77,
              78,
              79,
              80,
              81,
              82,
              83,
              84,
              85,
              86,
              87,
              88,
              89,
              90,
              91,
              92,
              93,
              94,
              95,
              96,
              97,
              98,
              99,
              100,
              101,
              102,
              103)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("lostCarrier", 2),
          ("noCarrier", 3),
          ("noDialTone", 4),
          ("busy", 5),
          ("modemWatchdogTimeout", 6),
          ("dtrDrop", 7),
          ("userHangup", 8),
          ("compressionProblem", 9),
          ("retrainFailure", 10),
          ("remoteLinkDisconnect", 11),
          ("abort", 12),
          ("inactivityTimeout", 13),
          ("dialStringError", 14),
          ("linkFailure", 15),
          ("modulationError", 16),
          ("dialTimeout", 17),
          ("remoteHangup", 18),
          ("mnp10ProtocolError", 19),
          ("lapmProtocolError", 20),
          ("faxClass2Error", 21),
          ("trainupFailure", 22),
          ("fallbackTerminate", 23),
          ("excessiveEC", 24),
          ("hostDrop", 25),
          ("terminate", 26),
          ("autoLogonError", 27),
          ("ccpNotSeen", 28),
          ("callbackFailed", 29),
          ("blacklist", 30),
          ("lapmTimeout", 31),
          ("reliableLinkTxTimeout", 32),
          ("dspAccessFailure", 33),
          ("cdOffTimeout", 34),
          ("codewordSizeMismatch", 35),
          ("dspDownloadFailure", 36),
          ("modemDrNone", 37),
          ("modemDrSoftwareReset", 38),
          ("modemDrEcTerminated", 39),
          ("modemDrBadMnp5Rxdata", 40),
          ("modemDrBadV42bisRxdata", 41),
          ("modemDrBadCopState", 42),
          ("modemDrAth", 43),
          ("modemDrAborted", 44),
          ("modemDrConnectTimeout", 45),
          ("modemDrResetDsp", 46),
          ("modemDrNoCarrier", 47),
          ("modemDrNoAbtDetected", 48),
          ("modemDrTrainupFailure", 49),
          ("modemDrRetrainLimit", 50),
          ("modemDrAbtEndFailure", 51),
          ("modemDrNoLr", 52),
          ("modemDrLrParam1", 53),
          ("modemDrLrIncompat", 54),
          ("modemDrRetransmitLimit", 55),
          ("modemDrInactivity", 56),
          ("modemDrProtocolError", 57),
          ("modemDrFallbackTerminate", 58),
          ("modemDrNoXid", 59),
          ("modemDrXidIncompat", 60),
          ("modemDrDisc", 61),
          ("modemDrDm", 62),
          ("modemDrBadNr", 63),
          ("modemDrSabmeOnline", 64),
          ("modemDrXidOnline", 65),
          ("modemDrLrOnline", 66),
          ("modemDrBadCmnd", 67),
          ("modemDrFrmrBadCmnd", 68),
          ("modemDrFrmrData", 69),
          ("modemDrFrmrLength", 70),
          ("modemDrFrmrBadNr", 71),
          ("modemDrLdNoLr", 72),
          ("modemDrLdLrParam1", 73),
          ("modemDrLdLrIncompat", 74),
          ("modemDrLdRetransLimit", 75),
          ("modemDrLdInactivity", 76),
          ("modemDrLdProtocol", 77),
          ("modemDrLdUser", 78),
          ("modemDrHostNonspecific", 79),
          ("modemDrHostBusy", 80),
          ("modemDrHostNoAnswer", 81),
          ("modemDrHostDtr", 82),
          ("modemDrHostAth", 83),
          ("modemDrHostNoDialtone", 84),
          ("modemDrHostNoCarrier", 85),
          ("modemDrHostAck", 86),
          ("modemDrMohClrd", 87),
          ("modemDrMohTimeout", 88),
          ("modemDrCotAck", 89),
          ("modemDrCotNak1", 90),
          ("modemDrCotNak2", 91),
          ("modemDrCotOff", 92),
          ("modemDrCotTimeout", 93),
          ("modemDrDcIllegalCodewordStepup", 94),
          ("modemDrDcIllegalTokenEmptyNode", 95),
          ("modemDrDcIllegalTokenTooLarge", 96),
          ("modemDrDcReservedCommand", 97),
          ("modemDrDcIllegalCharacterSizeStepup", 98),
          ("modemDrDcRxDictionaryFull", 99),
          ("modemDrDcRxHistoryFull", 100),
          ("modemDrDcRxStringSizeExceeded", 101),
          ("modemDrDcNegotiationError", 102),
          ("modemDrDcCompressionError", 103))
    )


_CmDisconnectReason_Type.__name__ = "Integer32"
_CmDisconnectReason_Object = MibTableColumn
cmDisconnectReason = _CmDisconnectReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 8),
    _CmDisconnectReason_Type()
)
cmDisconnectReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmDisconnectReason.setStatus("current")
if mibBuilder.loadTexts:
    cmDisconnectReason.setDescription("Indicates the reason that the last connection or call attempt disconnected. The meaning of each reason code is explained below: unknown: the failure reason is unknown or there has been no previous call. lostCarrier: the call was disconnected because the loss of carrier. noCarrier: the dial out attempt has failed because the modem detects no carrier. noDialTone: the dial out attempt has failed because the modem failed to detect a dial tone. busy: the call attempt failed because the modem detected a busy signal. modemWatchdogTimeout: the modem internal watchdog timer has expired. dtrDrop: DTR has been turned off while the modem is to disconnect on DTR drop. userHangup: normal disconnect where the user hangs up call. compressionProblem: the call is disconnected due to a problem detected during compression in the modem. retrainFailure: the modem did not successfully train and reach data mode on the previous connections. remoteLinkDisconnect: the remote link disconnected the connection. abort: the call was aborted. inactivityTimeout: the modem automatically hangs up because data is not sent or received within the inactivity time out. dialStringError: the dialed phone number is invalid. linkFailure: the modem detects a link failure. modulationError: the modem detects a modulation error. dialTimeout: the modem times out while attempting to dial. remoteHangup: the remote side hangs up the connection. mnp10ProtocolError: MNP10 Protocol Error. lapmProtocolError: LAPM Protocol Error. faxClass2Error: Fax Class 2 Error. trainupFailure: failure to trainup with a remote peer. fallbackTerminate: User has EC fallback set to disconnect. excessiveEC: Link loss due to excessive EC retransmissions. EC packet transmit limit exceeded. hostDrop: Host initiated link drop. terminate: Lost Carrier Microcom HDMS product relating to password security issues. autoLogonError: An autologon sequence did not complete successfully. ccpNotSeen: The Credit Card Prompt was not detected. callbackFailed: Applies to leased line connection. If after a switched line dialback due to a leased line connection failure, the switched line connection also fails and a connection can still not be made on the leased line, a disconnect occurs with this reason set. blacklist: In coutries that support blacklisting, an attempt was made to go off hook with a null dial string (ATD). lapmTimeout: Timed out waiting for a reply from remote. reliableLinkTxTimeout: Have not received the link acknowledgement in the first 30 seconds of the connection. dspAccessFailure: Timed out trying to access the DSP chip. cdOffTimeout: Timed out waiting for carrier to return after a retrain or rate renegotiation. codewordSizeMismatch: The codeword size are mismatched. dspDownloadFailure: Error during the DSP code download. The time taken to recover and repeat the download would take too long to complete the handshake.")
_CmCallDuration_Type = TimeTicks
_CmCallDuration_Object = MibTableColumn
cmCallDuration = _CmCallDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 9),
    _CmCallDuration_Type()
)
cmCallDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmCallDuration.setStatus("current")
if mibBuilder.loadTexts:
    cmCallDuration.setDescription("This object specifies the call duration of the current or previous call.")


class _CmCallPhoneNumber_Type(DisplayString):
    """Custom type cmCallPhoneNumber based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CmCallPhoneNumber_Type.__name__ = "DisplayString"
_CmCallPhoneNumber_Object = MibTableColumn
cmCallPhoneNumber = _CmCallPhoneNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 10),
    _CmCallPhoneNumber_Type()
)
cmCallPhoneNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmCallPhoneNumber.setStatus("current")
if mibBuilder.loadTexts:
    cmCallPhoneNumber.setDescription("The dialed outgoing telephone number of the current or previous call.")


class _CmCallerID_Type(DisplayString):
    """Custom type cmCallerID based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CmCallerID_Type.__name__ = "DisplayString"
_CmCallerID_Object = MibTableColumn
cmCallerID = _CmCallerID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 11),
    _CmCallerID_Type()
)
cmCallerID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmCallerID.setStatus("current")
if mibBuilder.loadTexts:
    cmCallerID.setDescription("The incoming caller identification of the current or previous call if this entry is not in the connected state.")


class _CmModulationSchemeUsed_Type(Integer32):
    """Custom type cmModulationSchemeUsed based on Integer32"""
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
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("bell103a", 2),
          ("bell212a", 3),
          ("v21", 4),
          ("v22", 5),
          ("v22bis", 6),
          ("v32", 7),
          ("v32bis", 8),
          ("vfc", 9),
          ("v34", 10),
          ("v17", 11),
          ("v29", 12),
          ("v33", 13),
          ("k56flex", 14),
          ("v23", 15),
          ("v32terbo", 16),
          ("v34plus", 17),
          ("v90", 18),
          ("v27ter", 19),
          ("v110", 20),
          ("piafs", 21))
    )


_CmModulationSchemeUsed_Type.__name__ = "Integer32"
_CmModulationSchemeUsed_Object = MibTableColumn
cmModulationSchemeUsed = _CmModulationSchemeUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 12),
    _CmModulationSchemeUsed_Type()
)
cmModulationSchemeUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmModulationSchemeUsed.setStatus("current")
if mibBuilder.loadTexts:
    cmModulationSchemeUsed.setDescription("The modem modulation scheme used in the current or previous call. This object is valid only for modems which have cmManageable to be true.")


class _CmProtocolUsed_Type(Integer32):
    """Custom type cmProtocolUsed based on Integer32"""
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("direct", 2),
          ("reliableMNP", 3),
          ("reliableLAPM", 4),
          ("syncMode", 5),
          ("asyncMode", 6),
          ("ara10", 7),
          ("ara20", 8),
          ("unknown", 9))
    )


_CmProtocolUsed_Type.__name__ = "Integer32"
_CmProtocolUsed_Object = MibTableColumn
cmProtocolUsed = _CmProtocolUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 13),
    _CmProtocolUsed_Type()
)
cmProtocolUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmProtocolUsed.setStatus("current")
if mibBuilder.loadTexts:
    cmProtocolUsed.setDescription("The modem protocol used in the current or previous call. This object is valid only for modems which have cmManageable to be true.")
_CmTXRate_Type = Gauge32
_CmTXRate_Object = MibTableColumn
cmTXRate = _CmTXRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 14),
    _CmTXRate_Type()
)
cmTXRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmTXRate.setStatus("current")
if mibBuilder.loadTexts:
    cmTXRate.setUnits("bits/second")
if mibBuilder.loadTexts:
    cmTXRate.setDescription("The speed of modem transmit rate of the current or previous call in bits per second. This object is valid only for modems which have cmManageable to be true.")
_CmRXRate_Type = Gauge32
_CmRXRate_Object = MibTableColumn
cmRXRate = _CmRXRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 15),
    _CmRXRate_Type()
)
cmRXRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmRXRate.setStatus("current")
if mibBuilder.loadTexts:
    cmRXRate.setUnits("bits/second")
if mibBuilder.loadTexts:
    cmRXRate.setDescription("The speed of modem receive rate of the current or previous call in bits per second. This object is valid only for modems which have cmManageable to be true.")


class _CmTXAnalogSignalLevel_Type(Integer32):
    """Custom type cmTXAnalogSignalLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-43, -9),
        ValueRangeConstraint(0, 0),
    )


_CmTXAnalogSignalLevel_Type.__name__ = "Integer32"
_CmTXAnalogSignalLevel_Object = MibTableColumn
cmTXAnalogSignalLevel = _CmTXAnalogSignalLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 16),
    _CmTXAnalogSignalLevel_Type()
)
cmTXAnalogSignalLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmTXAnalogSignalLevel.setStatus("current")
if mibBuilder.loadTexts:
    cmTXAnalogSignalLevel.setUnits("dBm")
if mibBuilder.loadTexts:
    cmTXAnalogSignalLevel.setDescription("The modem transmit analog signal level in the current or previous call. The unit used is in dBm. This object is valid for modems that have cmManageable set to true(1) otherwise 0 will be returned.")


class _CmRXAnalogSignalLevel_Type(Integer32):
    """Custom type cmRXAnalogSignalLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-128, -1),
        ValueRangeConstraint(0, 0),
    )


_CmRXAnalogSignalLevel_Type.__name__ = "Integer32"
_CmRXAnalogSignalLevel_Object = MibTableColumn
cmRXAnalogSignalLevel = _CmRXAnalogSignalLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 1, 1, 17),
    _CmRXAnalogSignalLevel_Type()
)
cmRXAnalogSignalLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmRXAnalogSignalLevel.setStatus("current")
if mibBuilder.loadTexts:
    cmRXAnalogSignalLevel.setUnits("dBm")
if mibBuilder.loadTexts:
    cmRXAnalogSignalLevel.setDescription("The modem transmit analog signal level in the current or previous call. The unit used is in dBm. This object is valid for modems that have cmManageable set to true(1) otherwise 0 will be returned.")
_CmLineConfigTable_Object = MibTable
cmLineConfigTable = _CmLineConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cmLineConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cmLineConfigTable.setDescription("A collection of objects that describe some of the configuration info of the modem.")
_CmLineConfigEntry_Object = MibTableRow
cmLineConfigEntry = _CmLineConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 2, 1)
)
if mibBuilder.loadTexts:
    cmLineConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmLineConfigEntry.setDescription("An entry in the table, containing configuration information about a single modem.")


class _CmATModePermit_Type(TruthValue):
    """Custom type cmATModePermit based on TruthValue"""
    defaultValue = 1


_CmATModePermit_Type.__name__ = "TruthValue"
_CmATModePermit_Object = MibTableColumn
cmATModePermit = _CmATModePermit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 2, 1, 1),
    _CmATModePermit_Type()
)
cmATModePermit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmATModePermit.setStatus("current")
if mibBuilder.loadTexts:
    cmATModePermit.setDescription("Direct Connect session is used for test and debugging purpose by using the modem AT commands through the out of band management port when cmManageable is true. This object specifies whether the Direct Connect session is permitted to be used at this modem. If cmManageable is true(1), Direct Connect session via the out of band port is allowed and false(2) indicates that it isn't allowed for the modem.")


class _CmStatusPolling_Type(TruthValue):
    """Custom type cmStatusPolling based on TruthValue"""
    defaultValue = 1


_CmStatusPolling_Type.__name__ = "TruthValue"
_CmStatusPolling_Object = MibTableColumn
cmStatusPolling = _CmStatusPolling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 2, 1, 2),
    _CmStatusPolling_Type()
)
cmStatusPolling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmStatusPolling.setStatus("current")
if mibBuilder.loadTexts:
    cmStatusPolling.setDescription("Modem status and events can be polled through the out of band management port when the cmManageable is true. This object specifies whether this status polling feature is enabled at this modem. If cmManageable is true(1), status polling will occur for the modem and false(2) indicates that no status polling will occur.")


class _CmBusyOutRequest_Type(TruthValue):
    """Custom type cmBusyOutRequest based on TruthValue"""
    defaultValue = 2


_CmBusyOutRequest_Type.__name__ = "TruthValue"
_CmBusyOutRequest_Object = MibTableColumn
cmBusyOutRequest = _CmBusyOutRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 2, 1, 3),
    _CmBusyOutRequest_Type()
)
cmBusyOutRequest.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmBusyOutRequest.setStatus("current")
if mibBuilder.loadTexts:
    cmBusyOutRequest.setDescription("This object is used to put modem out of service, i.e. modem cannot make calls or answer calls. If the modem to be busyout is handling a call, the busyout action will be taken after the current call is disconnected. After modem is busyout, the following commands can be applied to those modems - reset, bad modem, download modem firmware, etc. This is called nice or graceful busyout. The value of true(1) indicates the busyOut request has been issued to the modem, but the busyout could be pending. The management entity needs to query the cmState to see if the modem is successfully busied out. The value of false(2) indicates the modem is not given the busyOut command.")


class _CmShutdown_Type(TruthValue):
    """Custom type cmShutdown based on TruthValue"""
    defaultValue = 2


_CmShutdown_Type.__name__ = "TruthValue"
_CmShutdown_Object = MibTableColumn
cmShutdown = _CmShutdown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 2, 1, 4),
    _CmShutdown_Type()
)
cmShutdown.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmShutdown.setStatus("current")
if mibBuilder.loadTexts:
    cmShutdown.setDescription("This object is used to put modem out of service, i.e. modem cannot make calls or answer calls. This is a hard busyout command to bring the modem out of service immediately without waiting for the call to be ended normally. After modem is shutdown, the following commands can be applied to those modems - reset, bad modem, download modem firmware, etc. The value of true(1) indicates the hard busyout has been issued to the modem. The value of false(2) indicates the modem has not been hard busyout.")


class _CmHoldReset_Type(TruthValue):
    """Custom type cmHoldReset based on TruthValue"""
    defaultValue = 2


_CmHoldReset_Type.__name__ = "TruthValue"
_CmHoldReset_Object = MibTableColumn
cmHoldReset = _CmHoldReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 2, 1, 5),
    _CmHoldReset_Type()
)
cmHoldReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmHoldReset.setStatus("current")
if mibBuilder.loadTexts:
    cmHoldReset.setDescription("A command hold-reset will put the state of modem into reset mode until an inverse command to bring modem out of RESET mode. During the period of reset mode, this modem can not be used and is non-functional. This object is only valid when cmState is onHook, busiedOut, or disabled. The value of true(1) attempts to put the modem in reset mode, and the value of false(2) takes the modem out of reset. This object is not applicable for Mica modems.")


class _CmBad_Type(TruthValue):
    """Custom type cmBad based on TruthValue"""
    defaultValue = 2


_CmBad_Type.__name__ = "TruthValue"
_CmBad_Object = MibTableColumn
cmBad = _CmBad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 2, 1, 6),
    _CmBad_Type()
)
cmBad.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmBad.setStatus("current")
if mibBuilder.loadTexts:
    cmBad.setDescription("This object can hold modem out of service and marks the modem as suspected or proven to be bad. During the router start-up initialization sequence, modem back-to-back tests will test modems and mark those modems failing tests as bad modems. The management entity also can use this command to lock out the suspicious modem or unlock the modem to do further debugging or test. This command will be used accompanied with cmholdReset command to put modem out of service. This command doesn't do the reset. For a normally good modem, it can start handling calls after it exits from modem reset mode. For a bad modem, it cannot start handling calls after it exits from modem reset mode. The manager needs to take modem out of bad modem mode in order to handle calls. This object is only valid when cmState is onHook or busiedOut. The value of true(1) indicates the modem is suspected to be bad and its state is set to bad. The value of false(2) indicates the modem has not been suspected to be bad or has been re-marked as good.")
_CmLineStatisticsTable_Object = MibTable
cmLineStatisticsTable = _CmLineStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cmLineStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cmLineStatisticsTable.setDescription("A collection of objects that describe the status of the modem.")
_CmLineStatisticsEntry_Object = MibTableRow
cmLineStatisticsEntry = _CmLineStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1)
)
if mibBuilder.loadTexts:
    cmLineStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmLineStatisticsEntry.setDescription("An entry in the table, containing status information about a single modem.")
_CmRingNoAnswers_Type = Counter32
_CmRingNoAnswers_Object = MibTableColumn
cmRingNoAnswers = _CmRingNoAnswers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 1),
    _CmRingNoAnswers_Type()
)
cmRingNoAnswers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmRingNoAnswers.setStatus("current")
if mibBuilder.loadTexts:
    cmRingNoAnswers.setUnits("calls")
if mibBuilder.loadTexts:
    cmRingNoAnswers.setDescription("A counter to count the calls that ringing was detected but the call was not answered at this modem.")
_CmIncomingConnectionFailures_Type = Counter32
_CmIncomingConnectionFailures_Object = MibTableColumn
cmIncomingConnectionFailures = _CmIncomingConnectionFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 2),
    _CmIncomingConnectionFailures_Type()
)
cmIncomingConnectionFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmIncomingConnectionFailures.setStatus("current")
if mibBuilder.loadTexts:
    cmIncomingConnectionFailures.setUnits("calls")
if mibBuilder.loadTexts:
    cmIncomingConnectionFailures.setDescription("A counter that indicates the number of incoming connection requests that this modem answered in which it could not train with the other DCE. This object is valid only for modems which have cmManageable to be true.")
_CmIncomingConnectionCompletions_Type = Counter32
_CmIncomingConnectionCompletions_Object = MibTableColumn
cmIncomingConnectionCompletions = _CmIncomingConnectionCompletions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 3),
    _CmIncomingConnectionCompletions_Type()
)
cmIncomingConnectionCompletions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmIncomingConnectionCompletions.setStatus("current")
if mibBuilder.loadTexts:
    cmIncomingConnectionCompletions.setUnits("calls")
if mibBuilder.loadTexts:
    cmIncomingConnectionCompletions.setDescription("A counter that indicates the number of incoming connection requests that this modem answered and successfully trained with the other DCE. This object is valid only for modems which have cmManageable to be true.")
_CmOutgoingConnectionFailures_Type = Counter32
_CmOutgoingConnectionFailures_Object = MibTableColumn
cmOutgoingConnectionFailures = _CmOutgoingConnectionFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 4),
    _CmOutgoingConnectionFailures_Type()
)
cmOutgoingConnectionFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmOutgoingConnectionFailures.setStatus("current")
if mibBuilder.loadTexts:
    cmOutgoingConnectionFailures.setUnits("calls")
if mibBuilder.loadTexts:
    cmOutgoingConnectionFailures.setDescription("A counter that indicates the number of outgoing calls from this modem which successfully went off hook and dialed, in which it could not train with the other DCE. This object is valid only for modems which have cmManageable to be true.")
_CmOutgoingConnectionCompletions_Type = Counter32
_CmOutgoingConnectionCompletions_Object = MibTableColumn
cmOutgoingConnectionCompletions = _CmOutgoingConnectionCompletions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 5),
    _CmOutgoingConnectionCompletions_Type()
)
cmOutgoingConnectionCompletions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmOutgoingConnectionCompletions.setStatus("current")
if mibBuilder.loadTexts:
    cmOutgoingConnectionCompletions.setUnits("calls")
if mibBuilder.loadTexts:
    cmOutgoingConnectionCompletions.setDescription("A counter that indicates the number of outgoing calls from this modem which resulted in successfully training with the other DCE.This object is valid only for modems which have cmManageable to be true.")
_CmFailedDialAttempts_Type = Counter32
_CmFailedDialAttempts_Object = MibTableColumn
cmFailedDialAttempts = _CmFailedDialAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 6),
    _CmFailedDialAttempts_Type()
)
cmFailedDialAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmFailedDialAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cmFailedDialAttempts.setUnits("calls")
if mibBuilder.loadTexts:
    cmFailedDialAttempts.setDescription("A counter that indicates the number of call attempts that failed because the modem didn't go off hook, or there was no dial tone.")
_CmNoDialTones_Type = Counter32
_CmNoDialTones_Object = MibTableColumn
cmNoDialTones = _CmNoDialTones_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 7),
    _CmNoDialTones_Type()
)
cmNoDialTones.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmNoDialTones.setStatus("current")
if mibBuilder.loadTexts:
    cmNoDialTones.setUnits("calls")
if mibBuilder.loadTexts:
    cmNoDialTones.setDescription("A counter that indicates the number of times the dial tone expected but not received. This object is valid only for modems which have cmManageable to be true.")
_CmDialTimeouts_Type = Counter32
_CmDialTimeouts_Object = MibTableColumn
cmDialTimeouts = _CmDialTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 8),
    _CmDialTimeouts_Type()
)
cmDialTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmDialTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cmDialTimeouts.setUnits("calls")
if mibBuilder.loadTexts:
    cmDialTimeouts.setDescription("A counter that indicates the number of times the dial time-out occurred. This object is valid only for modems which have cmManageable to be true.")
_CmWatchdogTimeouts_Type = Counter32
_CmWatchdogTimeouts_Object = MibTableColumn
cmWatchdogTimeouts = _CmWatchdogTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 9),
    _CmWatchdogTimeouts_Type()
)
cmWatchdogTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmWatchdogTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cmWatchdogTimeouts.setUnits("calls")
if mibBuilder.loadTexts:
    cmWatchdogTimeouts.setDescription("The number of times the Call Processing watchdog timer has expired.")
_Cm2400OrLessConnections_Type = Counter32
_Cm2400OrLessConnections_Object = MibTableColumn
cm2400OrLessConnections = _Cm2400OrLessConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 10),
    _Cm2400OrLessConnections_Type()
)
cm2400OrLessConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cm2400OrLessConnections.setStatus("deprecated")
if mibBuilder.loadTexts:
    cm2400OrLessConnections.setUnits("calls")
if mibBuilder.loadTexts:
    cm2400OrLessConnections.setDescription("The number of connections initially established at a modulation speed of 2400 bits per second or less. This object is valid only for modems which have cmManageable to be true.")
_Cm2400To14400Connections_Type = Counter32
_Cm2400To14400Connections_Object = MibTableColumn
cm2400To14400Connections = _Cm2400To14400Connections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 11),
    _Cm2400To14400Connections_Type()
)
cm2400To14400Connections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cm2400To14400Connections.setStatus("deprecated")
if mibBuilder.loadTexts:
    cm2400To14400Connections.setUnits("calls")
if mibBuilder.loadTexts:
    cm2400To14400Connections.setDescription("The number of connections initially established at a modulation speed of greater than 2400 bits per second and less than 14400 bits per second. This object is valid only for modems which have cmManageable to be true.")
_CmGreaterThan14400Connections_Type = Counter32
_CmGreaterThan14400Connections_Object = MibTableColumn
cmGreaterThan14400Connections = _CmGreaterThan14400Connections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 12),
    _CmGreaterThan14400Connections_Type()
)
cmGreaterThan14400Connections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmGreaterThan14400Connections.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmGreaterThan14400Connections.setUnits("calls")
if mibBuilder.loadTexts:
    cmGreaterThan14400Connections.setDescription("The number of connections initially established at a modulation speed of greater than 14400 bits per second. This object is valid only for modems which have cmManageable to be true.")
_CmNoCarriers_Type = Counter32
_CmNoCarriers_Object = MibTableColumn
cmNoCarriers = _CmNoCarriers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 13),
    _CmNoCarriers_Type()
)
cmNoCarriers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmNoCarriers.setStatus("current")
if mibBuilder.loadTexts:
    cmNoCarriers.setUnits("calls")
if mibBuilder.loadTexts:
    cmNoCarriers.setDescription("A counter that indicates the number of times that the disconnect reason is no carrier. This object is valid only for modems which have cmManageable to be true.")
_CmLinkFailures_Type = Counter32
_CmLinkFailures_Object = MibTableColumn
cmLinkFailures = _CmLinkFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 14),
    _CmLinkFailures_Type()
)
cmLinkFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmLinkFailures.setStatus("current")
if mibBuilder.loadTexts:
    cmLinkFailures.setUnits("calls")
if mibBuilder.loadTexts:
    cmLinkFailures.setDescription("A counter that indicates the number of times that the disconnect reason is link failure. This object is valid only for modems which have cmManageable to be true.")
_CmProtocolErrors_Type = Counter32
_CmProtocolErrors_Object = MibTableColumn
cmProtocolErrors = _CmProtocolErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 15),
    _CmProtocolErrors_Type()
)
cmProtocolErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmProtocolErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmProtocolErrors.setUnits("errors")
if mibBuilder.loadTexts:
    cmProtocolErrors.setDescription("A counter that indicates the number of times that the out of band protocol error occurred. This object is valid only for modems which have cmManageable to be true.")
_CmPollingTimeouts_Type = Counter32
_CmPollingTimeouts_Object = MibTableColumn
cmPollingTimeouts = _CmPollingTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 16),
    _CmPollingTimeouts_Type()
)
cmPollingTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPollingTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cmPollingTimeouts.setUnits("errors")
if mibBuilder.loadTexts:
    cmPollingTimeouts.setDescription("A counter that indicates the number of times that the out of band protocol time-out error occurred. This object is valid only for modems which have cmManageable to be true.")
_CmTotalCallDuration_Type = Counter32
_CmTotalCallDuration_Object = MibTableColumn
cmTotalCallDuration = _CmTotalCallDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 3, 1, 17),
    _CmTotalCallDuration_Type()
)
cmTotalCallDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmTotalCallDuration.setStatus("current")
if mibBuilder.loadTexts:
    cmTotalCallDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    cmTotalCallDuration.setDescription("A counter that indicates total call duration on the modem. This includes the duration of all previous calls.")
_CmLineSpeedStatisticsTable_Object = MibTable
cmLineSpeedStatisticsTable = _CmLineSpeedStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cmLineSpeedStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cmLineSpeedStatisticsTable.setDescription("A collection of objects that describe the intial modem line speeds and connections")
_CmLineSpeedStatisticsEntry_Object = MibTableRow
cmLineSpeedStatisticsEntry = _CmLineSpeedStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 4, 1)
)
cmLineSpeedStatisticsEntry.setIndexNames(
    (0, "CISCO-MODEM-MGMT-MIB", "cmSlotIndex"),
    (0, "CISCO-MODEM-MGMT-MIB", "cmPortIndex"),
    (0, "CISCO-MODEM-MGMT-MIB", "cmInitialLineSpeed"),
)
if mibBuilder.loadTexts:
    cmLineSpeedStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmLineSpeedStatisticsEntry.setDescription("An entry in the table, containing initial speed and connection information about a single modem.")
_CmInitialLineSpeed_Type = Unsigned32
_CmInitialLineSpeed_Object = MibTableColumn
cmInitialLineSpeed = _CmInitialLineSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 4, 1, 1),
    _CmInitialLineSpeed_Type()
)
cmInitialLineSpeed.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmInitialLineSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cmInitialLineSpeed.setDescription("A discrete initial speed at which the given line may operate")
_CmInitialLineConnections_Type = Counter32
_CmInitialLineConnections_Object = MibTableColumn
cmInitialLineConnections = _CmInitialLineConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 4, 1, 2),
    _CmInitialLineConnections_Type()
)
cmInitialLineConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmInitialLineConnections.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmInitialLineConnections.setUnits("calls")
if mibBuilder.loadTexts:
    cmInitialLineConnections.setDescription("The number of connections initially established at a given modulation speed. An instance of this object will be only present for those speeds where one or more connections have occurred")
_CmInitialTxLineConnections_Type = Counter32
_CmInitialTxLineConnections_Object = MibTableColumn
cmInitialTxLineConnections = _CmInitialTxLineConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 4, 1, 3),
    _CmInitialTxLineConnections_Type()
)
cmInitialTxLineConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmInitialTxLineConnections.setStatus("current")
if mibBuilder.loadTexts:
    cmInitialTxLineConnections.setUnits("calls")
if mibBuilder.loadTexts:
    cmInitialTxLineConnections.setDescription("The number of Transmit connections initially established at a given modulation speed. An instance of this object will be only present for those speeds where one or more connections have occurred")
_CmInitialRxLineConnections_Type = Counter32
_CmInitialRxLineConnections_Object = MibTableColumn
cmInitialRxLineConnections = _CmInitialRxLineConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 3, 4, 1, 4),
    _CmInitialRxLineConnections_Type()
)
cmInitialRxLineConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmInitialRxLineConnections.setStatus("current")
if mibBuilder.loadTexts:
    cmInitialRxLineConnections.setUnits("calls")
if mibBuilder.loadTexts:
    cmInitialRxLineConnections.setDescription("The number of Receive connections initially established at a given modulation speed. An instance of this object will be only present for those speeds where one or more connections have occurred")
_CmNotificationConfig_ObjectIdentity = ObjectIdentity
cmNotificationConfig = _CmNotificationConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 4)
)
_CmStateNotifyEnable_Type = TruthValue
_CmStateNotifyEnable_Object = MibScalar
cmStateNotifyEnable = _CmStateNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 1, 4, 1),
    _CmStateNotifyEnable_Type()
)
cmStateNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmStateNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cmStateNotifyEnable.setDescription("This variable controls generation of the cmStateNotification. When this variable is 'true(1)', generation of cmStateNotification is enabled. When this variable is 'false(2)', generation of cmStateNotification is disabled. The default value is 'false(2)'. ")
_CmMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cmMIBNotificationPrefix = _CmMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 2)
)
_CmMIBNotifications_ObjectIdentity = ObjectIdentity
cmMIBNotifications = _CmMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 2, 0)
)
_CiscoModemMgmtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoModemMgmtMIBConformance = _CiscoModemMgmtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3)
)
_CiscoModemMgmtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoModemMgmtMIBCompliances = _CiscoModemMgmtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 1)
)
_CiscoModemMgmtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoModemMgmtMIBGroups = _CiscoModemMgmtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2)
)
cmLineStatusEntry.registerAugmentions(
    ("CISCO-MODEM-MGMT-MIB",
     "cmLineConfigEntry")
)
cmLineConfigEntry.setIndexNames(*cmLineStatusEntry.getIndexNames())
cmLineStatusEntry.registerAugmentions(
    ("CISCO-MODEM-MGMT-MIB",
     "cmLineStatisticsEntry")
)
cmLineStatisticsEntry.setIndexNames(*cmLineStatusEntry.getIndexNames())

# Managed Objects groups

cmSystemInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 1)
)
cmSystemInfoGroup.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmSystemInstalledModem"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemConfiguredGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemWatchdogTime"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemStatusPollTime"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemMaxRetries"))
)
if mibBuilder.loadTexts:
    cmSystemInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cmSystemInfoGroup.setDescription("A collection of objects providing system configuration and status information.")

cmGroupInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 2)
)
cmGroupInfoGroup.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmGroupTotalDevices"),
        ("CISCO-MODEM-MGMT-MIB", "cmPortIndex"))
)
if mibBuilder.loadTexts:
    cmGroupInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmGroupInfoGroup.setDescription("A collection of objects providing modem configuration and statistics information for modem groups.")

cmLineInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 3)
)
cmLineInfoGroup.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmInterface"),
        ("CISCO-MODEM-MGMT-MIB", "cmGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmManufacturerID"),
        ("CISCO-MODEM-MGMT-MIB", "cmProductDetails"),
        ("CISCO-MODEM-MGMT-MIB", "cmManageable"),
        ("CISCO-MODEM-MGMT-MIB", "cmState"),
        ("CISCO-MODEM-MGMT-MIB", "cmDisconnectReason"),
        ("CISCO-MODEM-MGMT-MIB", "cmCallDirection"),
        ("CISCO-MODEM-MGMT-MIB", "cmCallDuration"),
        ("CISCO-MODEM-MGMT-MIB", "cmCallPhoneNumber"),
        ("CISCO-MODEM-MGMT-MIB", "cmCallerID"),
        ("CISCO-MODEM-MGMT-MIB", "cmATModePermit"),
        ("CISCO-MODEM-MGMT-MIB", "cmStatusPolling"),
        ("CISCO-MODEM-MGMT-MIB", "cmBusyOutRequest"),
        ("CISCO-MODEM-MGMT-MIB", "cmShutdown"),
        ("CISCO-MODEM-MGMT-MIB", "cmHoldReset"),
        ("CISCO-MODEM-MGMT-MIB", "cmBad"),
        ("CISCO-MODEM-MGMT-MIB", "cmRingNoAnswers"),
        ("CISCO-MODEM-MGMT-MIB", "cmFailedDialAttempts"),
        ("CISCO-MODEM-MGMT-MIB", "cmWatchdogTimeouts"))
)
if mibBuilder.loadTexts:
    cmLineInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmLineInfoGroup.setDescription("A collection of objects providing modem configuration and statistics information for individual modem.")

cmManagedLineInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 4)
)
cmManagedLineInfoGroup.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmModulationSchemeUsed"),
        ("CISCO-MODEM-MGMT-MIB", "cmProtocolUsed"),
        ("CISCO-MODEM-MGMT-MIB", "cmTXRate"),
        ("CISCO-MODEM-MGMT-MIB", "cmRXRate"),
        ("CISCO-MODEM-MGMT-MIB", "cmTXAnalogSignalLevel"),
        ("CISCO-MODEM-MGMT-MIB", "cmRXAnalogSignalLevel"),
        ("CISCO-MODEM-MGMT-MIB", "cmIncomingConnectionFailures"),
        ("CISCO-MODEM-MGMT-MIB", "cmIncomingConnectionCompletions"),
        ("CISCO-MODEM-MGMT-MIB", "cmOutgoingConnectionFailures"),
        ("CISCO-MODEM-MGMT-MIB", "cmOutgoingConnectionCompletions"),
        ("CISCO-MODEM-MGMT-MIB", "cmNoDialTones"),
        ("CISCO-MODEM-MGMT-MIB", "cmDialTimeouts"),
        ("CISCO-MODEM-MGMT-MIB", "cm2400OrLessConnections"),
        ("CISCO-MODEM-MGMT-MIB", "cm2400To14400Connections"),
        ("CISCO-MODEM-MGMT-MIB", "cmGreaterThan14400Connections"),
        ("CISCO-MODEM-MGMT-MIB", "cmNoCarriers"),
        ("CISCO-MODEM-MGMT-MIB", "cmLinkFailures"),
        ("CISCO-MODEM-MGMT-MIB", "cmProtocolErrors"),
        ("CISCO-MODEM-MGMT-MIB", "cmPollingTimeouts"),
        ("CISCO-MODEM-MGMT-MIB", "cmTotalCallDuration"))
)
if mibBuilder.loadTexts:
    cmManagedLineInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmManagedLineInfoGroup.setDescription("A collection of objects providing modem configuration and statistics information for individual managed modems.")

cmLineSpeedInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 5)
)
cmLineSpeedInfoGroup.setObjects(
    ("CISCO-MODEM-MGMT-MIB", "cmInitialLineConnections")
)
if mibBuilder.loadTexts:
    cmLineSpeedInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cmLineSpeedInfoGroup.setDescription("A collection of objects providing modem configuration and statistics information for individual managed modems.")

cmSystemInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 6)
)
cmSystemInfoGroupRev1.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmSystemInstalledModem"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemConfiguredGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemWatchdogTime"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemStatusPollTime"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemMaxRetries"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemModemsInUse"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemModemsAvailable"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemModemsUnavailable"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemModemsOffline"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemModemsDead"))
)
if mibBuilder.loadTexts:
    cmSystemInfoGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cmSystemInfoGroupRev1.setDescription("A collection of objects providing system configuration and status information.")

cmLineSpeedInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 7)
)
cmLineSpeedInfoGroupRev1.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmInitialLineConnections"),
        ("CISCO-MODEM-MGMT-MIB", "cmInitialTxLineConnections"),
        ("CISCO-MODEM-MGMT-MIB", "cmInitialRxLineConnections"))
)
if mibBuilder.loadTexts:
    cmLineSpeedInfoGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmLineSpeedInfoGroupRev1.setDescription("A collection of objects providing modem configuration and statistics information for individual managed modems.")

cmManagedLineInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 8)
)
cmManagedLineInfoGroupRev1.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmModulationSchemeUsed"),
        ("CISCO-MODEM-MGMT-MIB", "cmProtocolUsed"),
        ("CISCO-MODEM-MGMT-MIB", "cmTXRate"),
        ("CISCO-MODEM-MGMT-MIB", "cmRXRate"),
        ("CISCO-MODEM-MGMT-MIB", "cmTXAnalogSignalLevel"),
        ("CISCO-MODEM-MGMT-MIB", "cmRXAnalogSignalLevel"),
        ("CISCO-MODEM-MGMT-MIB", "cmIncomingConnectionFailures"),
        ("CISCO-MODEM-MGMT-MIB", "cmIncomingConnectionCompletions"),
        ("CISCO-MODEM-MGMT-MIB", "cmOutgoingConnectionFailures"),
        ("CISCO-MODEM-MGMT-MIB", "cmOutgoingConnectionCompletions"),
        ("CISCO-MODEM-MGMT-MIB", "cmNoDialTones"),
        ("CISCO-MODEM-MGMT-MIB", "cmDialTimeouts"),
        ("CISCO-MODEM-MGMT-MIB", "cm2400OrLessConnections"),
        ("CISCO-MODEM-MGMT-MIB", "cm2400To14400Connections"),
        ("CISCO-MODEM-MGMT-MIB", "cmGreaterThan14400Connections"),
        ("CISCO-MODEM-MGMT-MIB", "cmNoCarriers"),
        ("CISCO-MODEM-MGMT-MIB", "cmLinkFailures"),
        ("CISCO-MODEM-MGMT-MIB", "cmProtocolErrors"),
        ("CISCO-MODEM-MGMT-MIB", "cmPollingTimeouts"),
        ("CISCO-MODEM-MGMT-MIB", "cmTotalCallDuration"))
)
if mibBuilder.loadTexts:
    cmManagedLineInfoGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmManagedLineInfoGroupRev1.setDescription("A collection of objects providing modem configuration and statistics information for individual managed modems.")

cmNotificationConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 9)
)
cmNotificationConfigGroup.setObjects(
    ("CISCO-MODEM-MGMT-MIB", "cmStateNotifyEnable")
)
if mibBuilder.loadTexts:
    cmNotificationConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmNotificationConfigGroup.setDescription("Objects for configuring the notification behavior of this MIB. ")

cmLineSpeedInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 11)
)
cmLineSpeedInfoGroupRev2.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmInitialTxLineConnections"),
        ("CISCO-MODEM-MGMT-MIB", "cmInitialRxLineConnections"))
)
if mibBuilder.loadTexts:
    cmLineSpeedInfoGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cmLineSpeedInfoGroupRev2.setDescription("A collection of objects providing modem configuration and statistics information for individual managed modems.")

cmManagedLineInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 12)
)
cmManagedLineInfoGroupRev2.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmModulationSchemeUsed"),
        ("CISCO-MODEM-MGMT-MIB", "cmProtocolUsed"),
        ("CISCO-MODEM-MGMT-MIB", "cmTXRate"),
        ("CISCO-MODEM-MGMT-MIB", "cmRXRate"),
        ("CISCO-MODEM-MGMT-MIB", "cmTXAnalogSignalLevel"),
        ("CISCO-MODEM-MGMT-MIB", "cmRXAnalogSignalLevel"),
        ("CISCO-MODEM-MGMT-MIB", "cmIncomingConnectionFailures"),
        ("CISCO-MODEM-MGMT-MIB", "cmIncomingConnectionCompletions"),
        ("CISCO-MODEM-MGMT-MIB", "cmOutgoingConnectionFailures"),
        ("CISCO-MODEM-MGMT-MIB", "cmOutgoingConnectionCompletions"),
        ("CISCO-MODEM-MGMT-MIB", "cmNoDialTones"),
        ("CISCO-MODEM-MGMT-MIB", "cmDialTimeouts"),
        ("CISCO-MODEM-MGMT-MIB", "cmNoCarriers"),
        ("CISCO-MODEM-MGMT-MIB", "cmLinkFailures"),
        ("CISCO-MODEM-MGMT-MIB", "cmProtocolErrors"),
        ("CISCO-MODEM-MGMT-MIB", "cmPollingTimeouts"),
        ("CISCO-MODEM-MGMT-MIB", "cmTotalCallDuration"))
)
if mibBuilder.loadTexts:
    cmManagedLineInfoGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cmManagedLineInfoGroupRev2.setDescription("A collection of objects providing modem configuration and statistics information for individual managed modems.")


# Notification objects

cmStateNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 2, 0, 1)
)
cmStateNotification.setObjects(
    ("CISCO-MODEM-MGMT-MIB", "cmState")
)
if mibBuilder.loadTexts:
    cmStateNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmStateNotification.setDescription("A modem port state change notification is generated whenever the port transitions to a state where it is offline due to a failure or administrative action. The values of cmState which will trigger this notification are: busiedOut(5) - Administratively out of service disabled(6) - Administratively out of service bad(7) - Internally detected failure or administrative action loopback(8) - Testing downloadFirmware(9) - Administrative action downloadFirmwareFailed(10) - Internally detected failure ")


# Notifications groups

cmNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 2, 10)
)
cmNotificationGroup.setObjects(
    ("CISCO-MODEM-MGMT-MIB", "cmStateNotification")
)
if mibBuilder.loadTexts:
    cmNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmNotificationGroup.setDescription("The collection of notifications used for monitoring modem status")


# Agent capabilities


# Module compliance

ciscoModemMgmtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 1, 1)
)
ciscoModemMgmtMIBCompliance.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmSystemInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmGroupInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmManagedLineInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBCompliance.setDescription("The compliance statement for entities which implement the cisco Modem Management MIB")

ciscoModemMgmtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 1, 2)
)
ciscoModemMgmtMIBComplianceRev1.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmSystemInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmGroupInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmManagedLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineSpeedInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev1.setDescription("The compliance statement for entities which implement the cisco Modem Management MIB")

ciscoModemMgmtMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 1, 3)
)
ciscoModemMgmtMIBComplianceRev2.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmSystemInfoGroupRev1"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmGroupInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmManagedLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineSpeedInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev2.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev2.setDescription("The compliance statement for entities which implement the cisco Modem Management MIB")

ciscoModemMgmtMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 1, 4)
)
ciscoModemMgmtMIBComplianceRev3.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmSystemInfoGroupRev1"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmGroupInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmManagedLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineSpeedInfoGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev3.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev3.setDescription("The compliance statement for entities which implement the cisco Modem Management MIB")

ciscoModemMgmtMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 1, 5)
)
ciscoModemMgmtMIBComplianceRev4.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmGroupInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineSpeedInfoGroupRev1"),
        ("CISCO-MODEM-MGMT-MIB", "cmManagedLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemInfoGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev4.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev4.setDescription("The compliance statement for entities which implement the cisco Modem Management MIB")

ciscoModemMgmtMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 1, 6)
)
ciscoModemMgmtMIBComplianceRev5.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmGroupInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineSpeedInfoGroupRev1"),
        ("CISCO-MODEM-MGMT-MIB", "cmManagedLineInfoGroupRev1"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemInfoGroupRev1"),
        ("CISCO-MODEM-MGMT-MIB", "cmNotificationConfigGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev5.setDescription("The compliance statement for entities which implement the cisco Modem Management MIB")

ciscoModemMgmtMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 47, 3, 1, 7)
)
ciscoModemMgmtMIBComplianceRev6.setObjects(
      *(("CISCO-MODEM-MGMT-MIB", "cmGroupInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineSpeedInfoGroupRev2"),
        ("CISCO-MODEM-MGMT-MIB", "cmManagedLineInfoGroupRev2"),
        ("CISCO-MODEM-MGMT-MIB", "cmLineInfoGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmSystemInfoGroupRev1"),
        ("CISCO-MODEM-MGMT-MIB", "cmNotificationConfigGroup"),
        ("CISCO-MODEM-MGMT-MIB", "cmNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev6.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoModemMgmtMIBComplianceRev6.setDescription("The compliance statement for entities which implement the cisco Modem Management MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MODEM-MGMT-MIB",
    **{"ciscoModemMgmtMIB": ciscoModemMgmtMIB,
       "ciscoModemMgmtMIBObjects": ciscoModemMgmtMIBObjects,
       "cmSystemInfo": cmSystemInfo,
       "cmSystemInstalledModem": cmSystemInstalledModem,
       "cmSystemConfiguredGroup": cmSystemConfiguredGroup,
       "cmSystemWatchdogTime": cmSystemWatchdogTime,
       "cmSystemStatusPollTime": cmSystemStatusPollTime,
       "cmSystemMaxRetries": cmSystemMaxRetries,
       "cmSystemModemsInUse": cmSystemModemsInUse,
       "cmSystemModemsAvailable": cmSystemModemsAvailable,
       "cmSystemModemsUnavailable": cmSystemModemsUnavailable,
       "cmSystemModemsOffline": cmSystemModemsOffline,
       "cmSystemModemsDead": cmSystemModemsDead,
       "cmGroupInfo": cmGroupInfo,
       "cmGroupTable": cmGroupTable,
       "cmGroupEntry": cmGroupEntry,
       "cmGroupIndex": cmGroupIndex,
       "cmGroupTotalDevices": cmGroupTotalDevices,
       "cmGroupMemberTable": cmGroupMemberTable,
       "cmGroupMemberEntry": cmGroupMemberEntry,
       "cmSlotIndex": cmSlotIndex,
       "cmPortIndex": cmPortIndex,
       "cmLineInfo": cmLineInfo,
       "cmLineStatusTable": cmLineStatusTable,
       "cmLineStatusEntry": cmLineStatusEntry,
       "cmInterface": cmInterface,
       "cmGroup": cmGroup,
       "cmManufacturerID": cmManufacturerID,
       "cmProductDetails": cmProductDetails,
       "cmManageable": cmManageable,
       "cmState": cmState,
       "cmCallDirection": cmCallDirection,
       "cmDisconnectReason": cmDisconnectReason,
       "cmCallDuration": cmCallDuration,
       "cmCallPhoneNumber": cmCallPhoneNumber,
       "cmCallerID": cmCallerID,
       "cmModulationSchemeUsed": cmModulationSchemeUsed,
       "cmProtocolUsed": cmProtocolUsed,
       "cmTXRate": cmTXRate,
       "cmRXRate": cmRXRate,
       "cmTXAnalogSignalLevel": cmTXAnalogSignalLevel,
       "cmRXAnalogSignalLevel": cmRXAnalogSignalLevel,
       "cmLineConfigTable": cmLineConfigTable,
       "cmLineConfigEntry": cmLineConfigEntry,
       "cmATModePermit": cmATModePermit,
       "cmStatusPolling": cmStatusPolling,
       "cmBusyOutRequest": cmBusyOutRequest,
       "cmShutdown": cmShutdown,
       "cmHoldReset": cmHoldReset,
       "cmBad": cmBad,
       "cmLineStatisticsTable": cmLineStatisticsTable,
       "cmLineStatisticsEntry": cmLineStatisticsEntry,
       "cmRingNoAnswers": cmRingNoAnswers,
       "cmIncomingConnectionFailures": cmIncomingConnectionFailures,
       "cmIncomingConnectionCompletions": cmIncomingConnectionCompletions,
       "cmOutgoingConnectionFailures": cmOutgoingConnectionFailures,
       "cmOutgoingConnectionCompletions": cmOutgoingConnectionCompletions,
       "cmFailedDialAttempts": cmFailedDialAttempts,
       "cmNoDialTones": cmNoDialTones,
       "cmDialTimeouts": cmDialTimeouts,
       "cmWatchdogTimeouts": cmWatchdogTimeouts,
       "cm2400OrLessConnections": cm2400OrLessConnections,
       "cm2400To14400Connections": cm2400To14400Connections,
       "cmGreaterThan14400Connections": cmGreaterThan14400Connections,
       "cmNoCarriers": cmNoCarriers,
       "cmLinkFailures": cmLinkFailures,
       "cmProtocolErrors": cmProtocolErrors,
       "cmPollingTimeouts": cmPollingTimeouts,
       "cmTotalCallDuration": cmTotalCallDuration,
       "cmLineSpeedStatisticsTable": cmLineSpeedStatisticsTable,
       "cmLineSpeedStatisticsEntry": cmLineSpeedStatisticsEntry,
       "cmInitialLineSpeed": cmInitialLineSpeed,
       "cmInitialLineConnections": cmInitialLineConnections,
       "cmInitialTxLineConnections": cmInitialTxLineConnections,
       "cmInitialRxLineConnections": cmInitialRxLineConnections,
       "cmNotificationConfig": cmNotificationConfig,
       "cmStateNotifyEnable": cmStateNotifyEnable,
       "cmMIBNotificationPrefix": cmMIBNotificationPrefix,
       "cmMIBNotifications": cmMIBNotifications,
       "cmStateNotification": cmStateNotification,
       "ciscoModemMgmtMIBConformance": ciscoModemMgmtMIBConformance,
       "ciscoModemMgmtMIBCompliances": ciscoModemMgmtMIBCompliances,
       "ciscoModemMgmtMIBCompliance": ciscoModemMgmtMIBCompliance,
       "ciscoModemMgmtMIBComplianceRev1": ciscoModemMgmtMIBComplianceRev1,
       "ciscoModemMgmtMIBComplianceRev2": ciscoModemMgmtMIBComplianceRev2,
       "ciscoModemMgmtMIBComplianceRev3": ciscoModemMgmtMIBComplianceRev3,
       "ciscoModemMgmtMIBComplianceRev4": ciscoModemMgmtMIBComplianceRev4,
       "ciscoModemMgmtMIBComplianceRev5": ciscoModemMgmtMIBComplianceRev5,
       "ciscoModemMgmtMIBComplianceRev6": ciscoModemMgmtMIBComplianceRev6,
       "ciscoModemMgmtMIBGroups": ciscoModemMgmtMIBGroups,
       "cmSystemInfoGroup": cmSystemInfoGroup,
       "cmGroupInfoGroup": cmGroupInfoGroup,
       "cmLineInfoGroup": cmLineInfoGroup,
       "cmManagedLineInfoGroup": cmManagedLineInfoGroup,
       "cmLineSpeedInfoGroup": cmLineSpeedInfoGroup,
       "cmSystemInfoGroupRev1": cmSystemInfoGroupRev1,
       "cmLineSpeedInfoGroupRev1": cmLineSpeedInfoGroupRev1,
       "cmManagedLineInfoGroupRev1": cmManagedLineInfoGroupRev1,
       "cmNotificationConfigGroup": cmNotificationConfigGroup,
       "cmNotificationGroup": cmNotificationGroup,
       "cmLineSpeedInfoGroupRev2": cmLineSpeedInfoGroupRev2,
       "cmManagedLineInfoGroupRev2": cmManagedLineInfoGroupRev2}
)
