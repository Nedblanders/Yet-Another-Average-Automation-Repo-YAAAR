# SNMP MIB module (CISCO-6200-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-C6200-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:35 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

cisco6200MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 26)
)
if mibBuilder.loadTexts:
    cisco6200MIB.setRevisions(
        ("1998-02-26 00:00",)
    )
if mibBuilder.loadTexts:
    cisco6200MIB.setLastUpdated("9807280000Z")
if mibBuilder.loadTexts:
    cisco6200MIB.setOrganization("Cisco System, Inc.")
if mibBuilder.loadTexts:
    cisco6200MIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-c6200@cisco.com")
if mibBuilder.loadTexts:
    cisco6200MIB.setDescription("This MIB provides CISCO 6200 product information It is structured as following groups: system - not part of indices, defines system, slot and port level scalars.")


# Types definitions


# TEXTUAL-CONVENTIONS



class C6200CardType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(-1,
              1,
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
        *(("none", -1),
          ("oc3si", 1),
          ("ctl", 2),
          ("cap8", 3),
          ("cap16", 4),
          ("oc3ss", 5),
          ("oc3mm", 6),
          ("stm1si", 7),
          ("stm1mm", 8),
          ("dmt8", 9))
    )

    if mibBuilder.loadTexts:
        description = "Represents card types contained in the C6200 product lines. oc3si - one port, single mode, intermediate reach OC3 - based interface card ctl - controller card cap8 - eight port CAP RADSL interface card cap16 - sixteen port CAP RADSL interface card oc3ss - one port, single mode, short reach OC3 based - interface card oc3mm - one port, multi mode OC3 based interface card stm1si - one port, single mode, intermediate reach STM1 based interface card stm1mm - one port, multi mode STM1 based interface card dmt8 - eight port DMT RADSL interface card none - marks slot as vacant"


class CommandValue(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ready", 1),
          ("execute", 2))
    )

    if mibBuilder.loadTexts:
        description = "This parameter controls execution of a command. The intended command can be triggered by setting its value to execute. Its value goes back to ready when intended command execution is complete."


class AlarmLevel(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("minor", 2),
          ("major", 3),
          ("critical", 4),
          ("unknown", 5))
    )

    if mibBuilder.loadTexts:
        description = "Represents error status."


class InterfaceStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )

    if mibBuilder.loadTexts:
        description = "Represents interface status."


class TestStatus(TextualConvention, Integer32):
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
        *(("inactive", 1),
          ("active", 2),
          ("pass", 3),
          ("fail", 4),
          ("aborted", 5),
          ("waiting", 6))
    )

    if mibBuilder.loadTexts:
        description = "Represents status of the test per subscriber line. Please refer to lineTestTable for details on how to start a test. Once test completes or aborted, status stays as pass, fail, or aborted respectively until user clears it by setting it to inactive or starts new test and that operation changes this to active."


class TestType(TextualConvention, Integer32):
    status = "current"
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
        *(("none", 0),
          ("lineQuality", 1),
          ("capHardware", 2),
          ("dmtLocalTest", 3))
    )

    if mibBuilder.loadTexts:
        description = "Represents Types of tests support per line."


# MIB Managed Objects in the order of their OIDs

_Cisco6200MibObjects_ObjectIdentity = ObjectIdentity
cisco6200MibObjects = _Cisco6200MibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1)
)
_C62System_ObjectIdentity = ObjectIdentity
c62System = _C62System_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1)
)


class _SystemType_Type(Integer32):
    """Custom type systemType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1
        )
    )
    namedValues = NamedValues(
        ("c62OC3", 1)
    )


_SystemType_Type.__name__ = "Integer32"
_SystemType_Object = MibScalar
systemType = _SystemType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1, 1),
    _SystemType_Type()
)
systemType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    systemType.setStatus("current")
if mibBuilder.loadTexts:
    systemType.setDescription("This type provides specific details about C6200 system type and what kind of network interface it uses.")
_SystemAlarmLevel_Type = AlarmLevel
_SystemAlarmLevel_Object = MibScalar
systemAlarmLevel = _SystemAlarmLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1, 2),
    _SystemAlarmLevel_Type()
)
systemAlarmLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    systemAlarmLevel.setStatus("current")
if mibBuilder.loadTexts:
    systemAlarmLevel.setDescription("This reflects the alarm level of the C6200 system. It is the aggregation of the slot/port level alarms. Alarm levels supported at the system level are none, minor, major and critical. Unknown has no meaning.")
_SystemAlarmLevelChngCounter_Type = Counter32
_SystemAlarmLevelChngCounter_Object = MibScalar
systemAlarmLevelChngCounter = _SystemAlarmLevelChngCounter_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1, 3),
    _SystemAlarmLevelChngCounter_Type()
)
systemAlarmLevelChngCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    systemAlarmLevelChngCounter.setStatus("current")
if mibBuilder.loadTexts:
    systemAlarmLevelChngCounter.setDescription("Counter indicating a change in the system alarm level due to change either at the slot or port alarm level. This will be incremented by the system whenever any new alarm is raised or cleared at slot or port level. This is needed as rising or clearing of an alarm at port or slot level may not cause systemAlarmLevel to change. This counter, in such case helps manager application to recognize that alarm levels below system level has changed without causing change in the systemAlarmLevel. e.g. Say: System has two subscriber lines experiencing a minor alarm condition. systemAlarmLevel will be a minor alarm in such case. Now if one of the port level minor alarms clear, a port alarm level would become OK but the system and slot alarm levels may stay as a minor alarm.")
_SystemReset_Type = CommandValue
_SystemReset_Object = MibScalar
systemReset = _SystemReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1, 4),
    _SystemReset_Type()
)
systemReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    systemReset.setStatus("current")
if mibBuilder.loadTexts:
    systemReset.setDescription("This parameter allows user to reboot the system with system configuration from NVRAM (non-volatile memory). It can be used for following purposes: (1) Undo changes made to the system and not yet saved in the NVRAM. (2) Force the system to reboot from NVRAM configuration. This command disrupts service to all the subscribers associated with the system, so it should be use sparingly.")
_SystemSaveCnfg_Type = CommandValue
_SystemSaveCnfg_Object = MibScalar
systemSaveCnfg = _SystemSaveCnfg_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1, 5),
    _SystemSaveCnfg_Type()
)
systemSaveCnfg.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    systemSaveCnfg.setStatus("current")
if mibBuilder.loadTexts:
    systemSaveCnfg.setDescription("This parameter allows user/operator to make system changes permanent. It causes system to write the system configuration on a non-volatile memory (NVRAM). There is no need to restart the system to make these changes effective.")
_SystemProvChngCounter_Type = Counter32
_SystemProvChngCounter_Object = MibScalar
systemProvChngCounter = _SystemProvChngCounter_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1, 6),
    _SystemProvChngCounter_Type()
)
systemProvChngCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    systemProvChngCounter.setStatus("current")
if mibBuilder.loadTexts:
    systemProvChngCounter.setDescription("Counter indicating a card or subscriber provisioning change. This will be incremented by the system whenever any change is made. This is used to avoid unneccessary polling.")
_SystemHClockAlarmLevel_Type = AlarmLevel
_SystemHClockAlarmLevel_Object = MibScalar
systemHClockAlarmLevel = _SystemHClockAlarmLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1, 7),
    _SystemHClockAlarmLevel_Type()
)
systemHClockAlarmLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    systemHClockAlarmLevel.setStatus("current")
if mibBuilder.loadTexts:
    systemHClockAlarmLevel.setDescription("This reflects the alarm level of the H-bus backplane clock. H-bus clock error results in critical alarm at the at system level (systemAlarmLevel = critical).")
_SystemFanAlarmLevel_Type = AlarmLevel
_SystemFanAlarmLevel_Object = MibScalar
systemFanAlarmLevel = _SystemFanAlarmLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1, 8),
    _SystemFanAlarmLevel_Type()
)
systemFanAlarmLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    systemFanAlarmLevel.setStatus("current")
if mibBuilder.loadTexts:
    systemFanAlarmLevel.setDescription("This reflects the alarm level of the fans. Error for this parameter indicates failure of one or more fans. This error results in minor alarm at the system level (systemAlarmLevel = minor).")
_SystemTemperatureAlarmLevel_Type = AlarmLevel
_SystemTemperatureAlarmLevel_Object = MibScalar
systemTemperatureAlarmLevel = _SystemTemperatureAlarmLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1, 9),
    _SystemTemperatureAlarmLevel_Type()
)
systemTemperatureAlarmLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    systemTemperatureAlarmLevel.setStatus("current")
if mibBuilder.loadTexts:
    systemTemperatureAlarmLevel.setDescription("This reflects the alarm level of the system temperature. When temperature exceeds system preconfigured system allowable limit this parameter indicates an error. This error results in minor alarm at the system level (systemAlarmLevel = minor).")
_SystemACO_Type = CommandValue
_SystemACO_Object = MibScalar
systemACO = _SystemACO_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 1, 10),
    _SystemACO_Type()
)
systemACO.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    systemACO.setStatus("current")
if mibBuilder.loadTexts:
    systemACO.setDescription("This parameter deactivates the audible alarm at the system. Audible alarm is generated by the system to announce detection of new alarm(s). Once deactivated, system may activate it again if it detects new additional alarm(s).")
_C62Slot_ObjectIdentity = ObjectIdentity
c62Slot = _C62Slot_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2)
)
_SlotTable_Object = MibTable
slotTable = _SlotTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 1)
)
if mibBuilder.loadTexts:
    slotTable.setStatus("current")
if mibBuilder.loadTexts:
    slotTable.setDescription("Table contains slot level information such as status, status change time, card type and software version. It is indexed using slot identifier. Empty entries are indicated using status empty and card type none. Operator can provision a new card in the system by setting slotCnfType parameter in this table. Changes to the slot configuration are temporary until user actually requests save operation through systemSaveCnfg. Only at that point system writes information in the NVRAM storage and information becomes permanent.")
_SlotEntry_Object = MibTableRow
slotEntry = _SlotEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 1, 1)
)
slotEntry.setIndexNames(
    (0, "CISCO-6200-MIB", "slotID"),
)
if mibBuilder.loadTexts:
    slotEntry.setStatus("current")
if mibBuilder.loadTexts:
    slotEntry.setDescription("Entry in the slot table")


class _SlotID_Type(Integer32):
    """Custom type slotID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 14),
    )


_SlotID_Type.__name__ = "Integer32"
_SlotID_Object = MibTableColumn
slotID = _SlotID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 1, 1, 1),
    _SlotID_Type()
)
slotID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    slotID.setStatus("current")
if mibBuilder.loadTexts:
    slotID.setDescription("Slot Identifier for the selected slot.")
_SlotType_Type = C6200CardType
_SlotType_Object = MibTableColumn
slotType = _SlotType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 1, 1, 2),
    _SlotType_Type()
)
slotType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slotType.setStatus("current")
if mibBuilder.loadTexts:
    slotType.setDescription("The current type of card in the physical cage, as reported by the system.")


class _SlotStatus_Type(Integer32):
    """Custom type slotStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("empty", 1),
          ("notProvisioned", 2),
          ("missing", 3),
          ("mismatch", 4),
          ("match", 5))
    )


_SlotStatus_Type.__name__ = "Integer32"
_SlotStatus_Object = MibTableColumn
slotStatus = _SlotStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 1, 1, 3),
    _SlotStatus_Type()
)
slotStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slotStatus.setStatus("current")
if mibBuilder.loadTexts:
    slotStatus.setDescription("The current status of the slot.")
_SlotSwVersion_Type = Integer32
_SlotSwVersion_Object = MibTableColumn
slotSwVersion = _SlotSwVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 1, 1, 4),
    _SlotSwVersion_Type()
)
slotSwVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slotSwVersion.setStatus("current")
if mibBuilder.loadTexts:
    slotSwVersion.setDescription("The currently active firmware version number as a positive whole number, e.g. 100.")
_SlotAlarmLevelChngCounter_Type = Counter32
_SlotAlarmLevelChngCounter_Object = MibTableColumn
slotAlarmLevelChngCounter = _SlotAlarmLevelChngCounter_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 1, 1, 5),
    _SlotAlarmLevelChngCounter_Type()
)
slotAlarmLevelChngCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slotAlarmLevelChngCounter.setStatus("current")
if mibBuilder.loadTexts:
    slotAlarmLevelChngCounter.setDescription("Counter indicating change in the port alarm level. This is needed as rising or clearing of an port level alarm may not cause slotAlarmLevel to change. This counter, in such case helps a manager application to recognize that the alarm levels below slot level have changed without change in the slotAlarmLevel (e.g. Say: a line card has two subscriber lines experiencing Minor alarm condition. The slot alarm level will be minor alarm in such case. Now if one of the port level minor alarms clear, the port alarm level would become OK but slot alarm level will stay as a minor alarm. Alarm level change includes rising or clearing of a new alarm at slot/port level).")
_SlotCnfType_Type = C6200CardType
_SlotCnfType_Object = MibTableColumn
slotCnfType = _SlotCnfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 1, 1, 6),
    _SlotCnfType_Type()
)
slotCnfType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    slotCnfType.setStatus("current")
if mibBuilder.loadTexts:
    slotCnfType.setDescription("Card type, as provisioned by the operator used to compare against card type reported by the system for monitoring purposes. If slotType and slotCnfType do not match and slotCnfType is not set to none, slotStatus is set to mismatch. This condition only clears when operator corrects the configuration to make them match. The valid card type for each slot is as follows: slot 1: oc3si, oc3mm, stm1si and stm1mm slot 2: ctl slot 3 & 4: none slot 5 - 14: cap8 and dmt8")
_SlotSubscriberChngCounter_Type = Counter32
_SlotSubscriberChngCounter_Object = MibTableColumn
slotSubscriberChngCounter = _SlotSubscriberChngCounter_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 1, 1, 7),
    _SlotSubscriberChngCounter_Type()
)
slotSubscriberChngCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slotSubscriberChngCounter.setStatus("current")
if mibBuilder.loadTexts:
    slotSubscriberChngCounter.setDescription("Counter indicating change in the subscriber table. This will be incremented by the slot whenever any change is made at the port level. This is used to avoid unneccessary polling at the subscriber table level.")
_SlotAlarmLevel_Type = AlarmLevel
_SlotAlarmLevel_Object = MibTableColumn
slotAlarmLevel = _SlotAlarmLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 1, 1, 8),
    _SlotAlarmLevel_Type()
)
slotAlarmLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    slotAlarmLevel.setStatus("current")
if mibBuilder.loadTexts:
    slotAlarmLevel.setDescription("This reflects the alarm level of the slot. It is the aggregation of the port level alarms. Alarm levels supported at the slot level are none, minor, major, critical and unknown.")


class _PortID_Type(Integer32):
    """Custom type portID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 64),
    )


_PortID_Type.__name__ = "Integer32"
_PortID_Object = MibScalar
portID = _PortID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 2, 2),
    _PortID_Type()
)
portID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    portID.setStatus("current")
if mibBuilder.loadTexts:
    portID.setDescription("Port Identifier on the targeted slot. PortID value depends on the slot type.")
_C62OCInterface_ObjectIdentity = ObjectIdentity
c62OCInterface = _C62OCInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3)
)
_OCInterfaceTable_Object = MibTable
oCInterfaceTable = _OCInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1)
)
if mibBuilder.loadTexts:
    oCInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    oCInterfaceTable.setDescription("This table contains SONET alarm information. It is indexed using slot and port identifier. Each object represents the alarm level of individual SONET alarm condition.")
_OCInterfaceEntry_Object = MibTableRow
oCInterfaceEntry = _OCInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1)
)
oCInterfaceEntry.setIndexNames(
    (0, "CISCO-6200-MIB", "slotID"),
    (0, "CISCO-6200-MIB", "portID"),
)
if mibBuilder.loadTexts:
    oCInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    oCInterfaceEntry.setDescription("Each entry represents a SONET alarm condition. Following are the definition of SONET level alarms: EQF - Equipment Failure (Local) (causes slotStatus to be critical) Near End Alarms (causes slotStatus to be critical): LOS - Loss of Signal LOF - Loss of Frame LAIS - Line Alarm Indication Signal LOP - Loss of Pointer PAIS - Path Alarm Indication Signal SLM - Signal Label Mismatch Far End Alarms: (causes slotStatus to be critical) LRFI - Line Remote Failure Indication PRFI - Path Remote Failure Indication Miscellaneous. Alarms: LOST - Loss Of Synchronization (causes slotStatus to be major) LOCD - Loss 0f Cell Delineation. (causes slotStatus to be critical) Individual alarm description describes any interdependencies between alarm types. It also contains port status and interface mode.")
_OCIAlarmLevel_Type = AlarmLevel
_OCIAlarmLevel_Object = MibTableColumn
oCIAlarmLevel = _OCIAlarmLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 2),
    _OCIAlarmLevel_Type()
)
oCIAlarmLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCIAlarmLevel.setStatus("current")
if mibBuilder.loadTexts:
    oCIAlarmLevel.setDescription("The current alarm level on the optical interface, may be none, major, critical or unknown. When the port is experiencing equipment failure or any of the near end alarm condition, the alarm level is marked critical. When the port is experiencing a far end alarm condition, the alarm level is marked major. When the port is in loopback mode, the alarm level is marked as unknown.")
_OCIEQF_Type = AlarmLevel
_OCIEQF_Object = MibTableColumn
oCIEQF = _OCIEQF_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 3),
    _OCIEQF_Type()
)
oCIEQF.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCIEQF.setStatus("current")
if mibBuilder.loadTexts:
    oCIEQF.setDescription("Local equipment failure indication. Possible values are none or critical. When this attribute is critical, all other alarm conditions are unknown.")
_OCILOS_Type = AlarmLevel
_OCILOS_Object = MibTableColumn
oCILOS = _OCILOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 4),
    _OCILOS_Type()
)
oCILOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCILOS.setStatus("current")
if mibBuilder.loadTexts:
    oCILOS.setDescription("Loss of signal indication. Possible values are none or critical. When this attribute is critical, oCILOF, oCILOP, oCILAIS, oCIPAIS, oCISLM, oCILRFI, oCIPRFI and oCILOCD are unknown.")
_OCILOF_Type = AlarmLevel
_OCILOF_Object = MibTableColumn
oCILOF = _OCILOF_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 5),
    _OCILOF_Type()
)
oCILOF.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCILOF.setStatus("current")
if mibBuilder.loadTexts:
    oCILOF.setDescription("Loss of frame indication. Possible values are none, critical or unknown. When this attribute is critical, oCILAIS, oCILOP, oCIPAIS, oCISLM, oCILRFI, oCIPRFI and oCILOCD are unknown.")
_OCILAIS_Type = AlarmLevel
_OCILAIS_Object = MibTableColumn
oCILAIS = _OCILAIS_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 6),
    _OCILAIS_Type()
)
oCILAIS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCILAIS.setStatus("current")
if mibBuilder.loadTexts:
    oCILAIS.setDescription("Line alarm indication signal. Possible values are none, critical or unknown. When this attribute is critical, oCILOP and oCISLM are unknown.")
_OCILOP_Type = AlarmLevel
_OCILOP_Object = MibTableColumn
oCILOP = _OCILOP_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 7),
    _OCILOP_Type()
)
oCILOP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCILOP.setStatus("current")
if mibBuilder.loadTexts:
    oCILOP.setDescription("Loss of pointer indication. Possible values are none, critical or unknown. When this attribute is critical, oCIPAIS, oCISLM and oCILOCD are unknown.")
_OCIPAIS_Type = AlarmLevel
_OCIPAIS_Object = MibTableColumn
oCIPAIS = _OCIPAIS_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 8),
    _OCIPAIS_Type()
)
oCIPAIS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCIPAIS.setStatus("current")
if mibBuilder.loadTexts:
    oCIPAIS.setDescription("Path alarm indication signal. Possible values are none, critical or unknown. When this attribute is critical, oCISLM is unknown.")
_OCISLM_Type = AlarmLevel
_OCISLM_Object = MibTableColumn
oCISLM = _OCISLM_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 9),
    _OCISLM_Type()
)
oCISLM.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCISLM.setStatus("current")
if mibBuilder.loadTexts:
    oCISLM.setDescription("Signal label mismatch indication. Possible values are none, critical or unknown.")
_OCILRFI_Type = AlarmLevel
_OCILRFI_Object = MibTableColumn
oCILRFI = _OCILRFI_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 10),
    _OCILRFI_Type()
)
oCILRFI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCILRFI.setStatus("current")
if mibBuilder.loadTexts:
    oCILRFI.setDescription("Line remote failure indication. Possible values are none, critical or unknown.")
_OCIPRFI_Type = AlarmLevel
_OCIPRFI_Object = MibTableColumn
oCIPRFI = _OCIPRFI_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 11),
    _OCIPRFI_Type()
)
oCIPRFI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCIPRFI.setStatus("current")
if mibBuilder.loadTexts:
    oCIPRFI.setDescription("Path remote failure indication. Possible values are none, critical or unknown.")
_OCILOST_Type = AlarmLevel
_OCILOST_Object = MibTableColumn
oCILOST = _OCILOST_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 12),
    _OCILOST_Type()
)
oCILOST.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCILOST.setStatus("current")
if mibBuilder.loadTexts:
    oCILOST.setDescription("Loss of synchronization indication. Possible values are none, major or unknown.")
_OCILOCD_Type = AlarmLevel
_OCILOCD_Object = MibTableColumn
oCILOCD = _OCILOCD_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 13),
    _OCILOCD_Type()
)
oCILOCD.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCILOCD.setStatus("current")
if mibBuilder.loadTexts:
    oCILOCD.setDescription("Loss of cell delineation. Possible values are none, critical or unknown.")


class _OCILoopMode_Type(Integer32):
    """Custom type oCILoopMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_OCILoopMode_Type.__name__ = "Integer32"
_OCILoopMode_Object = MibTableColumn
oCILoopMode = _OCILoopMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 1, 1, 14),
    _OCILoopMode_Type()
)
oCILoopMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    oCILoopMode.setStatus("current")
if mibBuilder.loadTexts:
    oCILoopMode.setDescription("This parameter puts the optical interface of C6200 system in facility (far end) loopback mode. It causes the node to loop all the traffic received on the optical interface back to the network. It does not generate any traffic or perform any kind of testing locally. This mode affects services to all the users connected through the node, so this facility must be used with care. User must set it back to disable mode once the testing completes. System will stay in loopback mode, if enabled, until the user disables the loop mode through NMS Manager or the system terminates - in which case loop mode is disabled automatically. It is only meaningful when the out of band management channel is used for management. It may not be useful when the in-band management channel is used for management traffic, as it causes breakdown in the management communications channel. The alarm level of the port is set to unknown while loopback mode is enabled.")
_OCPerfTable_Object = MibTable
oCPerfTable = _OCPerfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 2)
)
if mibBuilder.loadTexts:
    oCPerfTable.setStatus("current")
if mibBuilder.loadTexts:
    oCPerfTable.setDescription("This table contains SONET Performance parameters.")
_OCPerfEntry_Object = MibTableRow
oCPerfEntry = _OCPerfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 2, 1)
)
oCPerfEntry.setIndexNames(
    (0, "CISCO-6200-MIB", "slotID"),
    (0, "CISCO-6200-MIB", "portID"),
)
if mibBuilder.loadTexts:
    oCPerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    oCPerfEntry.setDescription("Each entry represents a SONET performance parameters for the targeted port.")
_OCPTxCellCount_Type = Counter32
_OCPTxCellCount_Object = MibTableColumn
oCPTxCellCount = _OCPTxCellCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 2, 1, 1),
    _OCPTxCellCount_Type()
)
oCPTxCellCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCPTxCellCount.setStatus("current")
if mibBuilder.loadTexts:
    oCPTxCellCount.setDescription("Count of number of non-idle ATM cells inserted into the transmit SONET payload since system start time. This is free running counter and rolls back to zero when the value exceeds 2^32.")
_OCPRxCellCount_Type = Counter32
_OCPRxCellCount_Object = MibTableColumn
oCPRxCellCount = _OCPRxCellCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 2, 1, 2),
    _OCPRxCellCount_Type()
)
oCPRxCellCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCPRxCellCount.setStatus("current")
if mibBuilder.loadTexts:
    oCPRxCellCount.setDescription("Count of number of ATM cells received at SONET interface since system start time. Idle cells and cells with uncorrectable header errors are not included in the count. This is a free running counter which rolls back to zero when the value exceeds 2^32.")
_OCPHecErrCount_Type = Counter32
_OCPHecErrCount_Object = MibTableColumn
oCPHecErrCount = _OCPHecErrCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 3, 2, 1, 3),
    _OCPHecErrCount_Type()
)
oCPHecErrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oCPHecErrCount.setStatus("current")
if mibBuilder.loadTexts:
    oCPHecErrCount.setDescription("A count of uncorrectable header errors since system start time. This is a free running counter which rolls back to zero when the value exceeds 2^32.")
_C62LineInterface_ObjectIdentity = ObjectIdentity
c62LineInterface = _C62LineInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4)
)
_LineInterfaceTable_Object = MibTable
lineInterfaceTable = _LineInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1)
)
if mibBuilder.loadTexts:
    lineInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    lineInterfaceTable.setDescription("The line table describes basic identification and runtime fault information on the individual subscriber line. A subscriber line consists of a port on the line card, Customer Premises Equipment (CPE) and a physical line connecting both. Fault monitoring is supported for both ends of the line. Subscriber line information consists of upstream (local port) information as well as downstream (Remote CPE) information. Downstream (ATU-C->ATU-R) information is reported by the individual port of the line card locally. Upstream (ATU-R->ATU-C) information is remote end (CPE) information which can be obtained via heartbeat messages generated by the CPE, other proprietary or standards based mechanisms. This information is proxied by the line card on the C6200 system. Entries in the table with non-assigned port have their mode disabled, so no service is available unless the port is configured and assigned to a subscriber.")
_LineInterfaceEntry_Object = MibTableRow
lineInterfaceEntry = _LineInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1)
)
lineInterfaceEntry.setIndexNames(
    (0, "CISCO-6200-MIB", "slotID"),
    (0, "CISCO-6200-MIB", "portID"),
)
if mibBuilder.loadTexts:
    lineInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    lineInterfaceEntry.setDescription("The entry describes the fields being supported by the line table.")
_LineAlarmLevel_Type = AlarmLevel
_LineAlarmLevel_Object = MibTableColumn
lineAlarmLevel = _LineAlarmLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 1),
    _LineAlarmLevel_Type()
)
lineAlarmLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineAlarmLevel.setStatus("current")
if mibBuilder.loadTexts:
    lineAlarmLevel.setDescription("The current alarm level of the port. Refer to TEXTUAL-CONVENTION section for details on AlarmLevel. Only following values for the AlarmLevel are possible for this attribute: none - Everything is fine minor - Local end or remote end is experiencing problems, e.g. (1) loss of Cell Delineation is observed on the downstream direction. (2) subscriberDwnLineRate and lineDwnLineRate do not match. (3) subscriberUpLineRate and lineUpLineRate do not match. (4) Both Up/down line rates do not match with the subscriber requested rates. (5) loss of signal is observed in the downstream direction for DMT cards and the object subscriberDMTLOSConfig is configured to alarm this condition. (6) loss of frame is observed in the downstream direction for DMT cards. unknown - Remote end is non-reachable. This could be either due to power down at the CPE or due to break in the connection between C6200 system and the CPE. This is exhibited by the lineDMTUpLOS alarm.")
_LineDwnSNRMargin_Type = Integer32
_LineDwnSNRMargin_Object = MibTableColumn
lineDwnSNRMargin = _LineDwnSNRMargin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 2),
    _LineDwnSNRMargin_Type()
)
lineDwnSNRMargin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDwnSNRMargin.setStatus("current")
if mibBuilder.loadTexts:
    lineDwnSNRMargin.setUnits("dB")
if mibBuilder.loadTexts:
    lineDwnSNRMargin.setDescription("In db, the difference between the current downstream signal to noise ratio and the SNR required for the selected line rate. as seen by the cpe. This object must be divided by 10 to obtain the real value for CAP only. Following are the possible values: Negative number - bad SNR margin for the desired line rate. 0 - adequate SNR (no margin) for the desired line rate. Positive number - Good SNR margin for the desired line rate. Higher number means better SNR margin and better line quality.")
_LineDwnLOCD_Type = AlarmLevel
_LineDwnLOCD_Object = MibTableColumn
lineDwnLOCD = _LineDwnLOCD_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 3),
    _LineDwnLOCD_Type()
)
lineDwnLOCD.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDwnLOCD.setStatus("deprecated")
if mibBuilder.loadTexts:
    lineDwnLOCD.setDescription("Downstream loss of cell delineation. It indicates that the cpe received cells on the line do not contain a valid header error check (HEC). This object is no longer supported.")
_LineDwnErrSecs_Type = Counter32
_LineDwnErrSecs_Object = MibTableColumn
lineDwnErrSecs = _LineDwnErrSecs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 4),
    _LineDwnErrSecs_Type()
)
lineDwnErrSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDwnErrSecs.setStatus("current")
if mibBuilder.loadTexts:
    lineDwnErrSecs.setDescription("Downstream count of errored seconds received by the cpe. An error second is a second with line quality problems due to a HEC error in CAP cards or CRC, LOS or SEF events in DMT cards.")
_LineDwnLineRate_Type = Gauge32
_LineDwnLineRate_Object = MibTableColumn
lineDwnLineRate = _LineDwnLineRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 5),
    _LineDwnLineRate_Type()
)
lineDwnLineRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDwnLineRate.setStatus("current")
if mibBuilder.loadTexts:
    lineDwnLineRate.setUnits("kbps")
if mibBuilder.loadTexts:
    lineDwnLineRate.setDescription("Current downstream line rate in kbps. It is adapted by the line card using rate adaptation logic.")
_LineUpSNRMargin_Type = Integer32
_LineUpSNRMargin_Object = MibTableColumn
lineUpSNRMargin = _LineUpSNRMargin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 6),
    _LineUpSNRMargin_Type()
)
lineUpSNRMargin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineUpSNRMargin.setStatus("current")
if mibBuilder.loadTexts:
    lineUpSNRMargin.setUnits("dB")
if mibBuilder.loadTexts:
    lineUpSNRMargin.setDescription("In db, the difference between the current upstream signal to noise ratio and the SNR required for the selected line rate as seen by the co. This object must be divided by 10 to obtain the real value for CAP only. Following are the possible values: Negative number - bad SNR margin for the desired line rate. 0 - adequate SNR (no margin) for the desired line rate. Positive number - Good SNR margin for the desired line rate. Higher number means better SNR margin and better line quality.")
_LineUpLOCD_Type = AlarmLevel
_LineUpLOCD_Object = MibTableColumn
lineUpLOCD = _LineUpLOCD_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 7),
    _LineUpLOCD_Type()
)
lineUpLOCD.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineUpLOCD.setStatus("current")
if mibBuilder.loadTexts:
    lineUpLOCD.setDescription("Upstream loss of cell delineation. It indicates that the co received cells on the line do not contain a valid header error check (HEC). This alarm will be marked unknown if lineDMTDwnLPR, lineDMTUpLOS or lineDMTUpLOF on a DMT card are minor.")
_LineUpErrSecs_Type = Counter32
_LineUpErrSecs_Object = MibTableColumn
lineUpErrSecs = _LineUpErrSecs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 8),
    _LineUpErrSecs_Type()
)
lineUpErrSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineUpErrSecs.setStatus("current")
if mibBuilder.loadTexts:
    lineUpErrSecs.setDescription("Upstream count of errored seconds recieved by the co. An error second is a second with line quality problems due to a HEC error. or CRC, LOS or SEF events in DMT cards.")
_LineUpLineRate_Type = Gauge32
_LineUpLineRate_Object = MibTableColumn
lineUpLineRate = _LineUpLineRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 9),
    _LineUpLineRate_Type()
)
lineUpLineRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineUpLineRate.setStatus("current")
if mibBuilder.loadTexts:
    lineUpLineRate.setUnits("kbps")
if mibBuilder.loadTexts:
    lineUpLineRate.setDescription("Current upstream line rate in kbps. This is adapted by the line card using rate adaptation logic.")


class _LineRateAlarm_Type(Integer32):
    """Custom type lineRateAlarm based on Integer32"""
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
        *(("ok", 1),
          ("down", 2),
          ("up", 3),
          ("downAndUp", 4))
    )


_LineRateAlarm_Type.__name__ = "Integer32"
_LineRateAlarm_Object = MibTableColumn
lineRateAlarm = _LineRateAlarm_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 10),
    _LineRateAlarm_Type()
)
lineRateAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineRateAlarm.setStatus("current")
if mibBuilder.loadTexts:
    lineRateAlarm.setDescription("This parameter is the comparison between actual (lineDwnLineRate/ lineUpLineRate) and the user requested line rates (subscriberDwnLineRate/subscriberUpLineRate). User requested rates are part of the subscriber section of the MIB. Following is the list of possible values: 1 - both the line rates match user requested rates. 2 - Downstream line rate does not match user requested rate. 3 - Upstream line rate does not match user requested rate. 4 - Both rates do not match user requested rates.")


class _LineMode_Type(Integer32):
    """Custom type lineMode based on Integer32"""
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
        *(("testing", 1),
          ("training", 2),
          ("active", 3),
          ("down", 4))
    )


_LineMode_Type.__name__ = "Integer32"
_LineMode_Object = MibTableColumn
lineMode = _LineMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 11),
    _LineMode_Type()
)
lineMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineMode.setStatus("current")
if mibBuilder.loadTexts:
    lineMode.setDescription("This parameter shows current mode of the line. The possible modes are as shown above. Normally line stays in active mode, if everything is fine. If the line test fails, it goes into training mode and tries to acquire next possible lower rate. The line can also go into the training mode when the line card is unable to communicate to the remote end. It does not come out of the training mode until it is able to acquire a user requested rate or a lower rate, if that is unattainable. This mode is changed by the system to down, when the subscriber line is administratively disabled.")
_LineDMTDwnAttenuation_Type = Gauge32
_LineDMTDwnAttenuation_Object = MibTableColumn
lineDMTDwnAttenuation = _LineDMTDwnAttenuation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 12),
    _LineDMTDwnAttenuation_Type()
)
lineDMTDwnAttenuation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTDwnAttenuation.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTDwnAttenuation.setUnits("dB")
if mibBuilder.loadTexts:
    lineDMTDwnAttenuation.setDescription("Measures downstream attenuation of the line reported by the CPE for the DMT card only. The units for this value are in decibels (dB). This object is instantiated for the CAP card.")
_LineDMTUpAttenuation_Type = Gauge32
_LineDMTUpAttenuation_Object = MibTableColumn
lineDMTUpAttenuation = _LineDMTUpAttenuation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 13),
    _LineDMTUpAttenuation_Type()
)
lineDMTUpAttenuation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTUpAttenuation.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTUpAttenuation.setUnits("dB")
if mibBuilder.loadTexts:
    lineDMTUpAttenuation.setDescription("Measures upstream attenuation of the line reported by the CO for the DMT card only. The units for this value are in decibels (dB). This object is instantiated for the CAP card.")
_LineDMTDwnLPR_Type = AlarmLevel
_LineDMTDwnLPR_Object = MibTableColumn
lineDMTDwnLPR = _LineDMTDwnLPR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 14),
    _LineDMTDwnLPR_Type()
)
lineDMTDwnLPR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTDwnLPR.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTDwnLPR.setDescription("Downstream loss of power indicator reported by the CPE for the DMT card only. Valid values are minor, unknown, or none. When this alarm is minor, lineUpLOS, lineUpLOF and lineUpLOCD are unknown. This object is instantiated for the CAP card.")
_LineDMTUpLOS_Type = AlarmLevel
_LineDMTUpLOS_Object = MibTableColumn
lineDMTUpLOS = _LineDMTUpLOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 15),
    _LineDMTUpLOS_Type()
)
lineDMTUpLOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTUpLOS.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTUpLOS.setDescription("Upstream loss of signal alarm indicator reported by the CO for the DMT card only. Valid values are minor or none. When this alarm is minor, lineDMTUpLOF and lineUpLOCD are unknown. This object is instantiated for the CAP card.")
_LineDMTUpLOF_Type = AlarmLevel
_LineDMTUpLOF_Object = MibTableColumn
lineDMTUpLOF = _LineDMTUpLOF_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 16),
    _LineDMTUpLOF_Type()
)
lineDMTUpLOF.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTUpLOF.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTUpLOF.setDescription("Upstream loss of frame alarm indicator reported by the CO for the DMT card only. Valid values are minor or none. When this alarm is minor, lineUpLOCD is unknown. This alarm value is unknown when lineDMTDwnLPR or lineDMTUpLOS is minor. This object is instantiated for the CAP card.")


class _LineDMTLoopback_Type(Integer32):
    """Custom type lineDMTLoopback based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("dslline", 2),
          ("local", 3))
    )


_LineDMTLoopback_Type.__name__ = "Integer32"
_LineDMTLoopback_Object = MibTableColumn
lineDMTLoopback = _LineDMTLoopback_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 1, 1, 17),
    _LineDMTLoopback_Type()
)
lineDMTLoopback.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineDMTLoopback.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTLoopback.setDescription("DMT supported ATM layer loopback. dslline loops all ATM cells toward the CO modem back to the CPE. Local loops all ATM cells sent by the ATM trunk card toward the ATM trunk card. When this object is not set to none, lineMode will be set to testing. This object is instantiated for the CAP card.")
_LinePerfTable_Object = MibTable
linePerfTable = _LinePerfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2)
)
if mibBuilder.loadTexts:
    linePerfTable.setStatus("current")
if mibBuilder.loadTexts:
    linePerfTable.setDescription("This table contains line performance parameters. It contains one entry per subscriber line. Only the ATU-C (local) performance parameters are reported in this table.")
_LinePerfEntry_Object = MibTableRow
linePerfEntry = _LinePerfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1)
)
linePerfEntry.setIndexNames(
    (0, "CISCO-6200-MIB", "slotID"),
    (0, "CISCO-6200-MIB", "portID"),
)
if mibBuilder.loadTexts:
    linePerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    linePerfEntry.setDescription("Each entry represents a performance parameter for the targeted subscriber line.")
_LineTxCellCount_Type = Counter32
_LineTxCellCount_Object = MibTableColumn
lineTxCellCount = _LineTxCellCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 1),
    _LineTxCellCount_Type()
)
lineTxCellCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineTxCellCount.setStatus("current")
if mibBuilder.loadTexts:
    lineTxCellCount.setDescription("Total cell count in the downstream direction (ATU-C->ATU-R) reported by the CPE. The counter value does not include cells with uncorrectable HEC errors. This is a free running counter which rolls back to zero when the value exceeds 2^32.")
_LineRxCellCount_Type = Counter32
_LineRxCellCount_Object = MibTableColumn
lineRxCellCount = _LineRxCellCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 2),
    _LineRxCellCount_Type()
)
lineRxCellCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineRxCellCount.setStatus("current")
if mibBuilder.loadTexts:
    lineRxCellCount.setDescription("Total cell count in the upstream direction (ATU-R->ATU-C) reported by the CO. The counter value does not include cells with uncorrectable HEC errors. This is a free running counter which rolls back to zero when the value exceeds 2^32.")
_LineHecErrCount_Type = Counter32
_LineHecErrCount_Object = MibTableColumn
lineHecErrCount = _LineHecErrCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 3),
    _LineHecErrCount_Type()
)
lineHecErrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineHecErrCount.setStatus("current")
if mibBuilder.loadTexts:
    lineHecErrCount.setDescription("Total HEC error count in the upstream (ATU-R->ATU-C) direction reported by the CO. This is a free running counter which rolls back to zero when the value exceeds 2^32.")
_LineDMTDwnFECCount_Type = Counter32
_LineDMTDwnFECCount_Object = MibTableColumn
lineDMTDwnFECCount = _LineDMTDwnFECCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 4),
    _LineDMTDwnFECCount_Type()
)
lineDMTDwnFECCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTDwnFECCount.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTDwnFECCount.setDescription("Downstream count of forward error correction (FEC) events reported by the CPE for the DMT card only.")
_LineDMTUpFECCount_Type = Counter32
_LineDMTUpFECCount_Object = MibTableColumn
lineDMTUpFECCount = _LineDMTUpFECCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 5),
    _LineDMTUpFECCount_Type()
)
lineDMTUpFECCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTUpFECCount.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTUpFECCount.setDescription("Upstream count of forward error correction (FEC) events reported by the CO for the DMT card only. This object is instantiated for the CAP card.")
_LineDMTDwnCRCCount_Type = Counter32
_LineDMTDwnCRCCount_Object = MibTableColumn
lineDMTDwnCRCCount = _LineDMTDwnCRCCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 6),
    _LineDMTDwnCRCCount_Type()
)
lineDMTDwnCRCCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTDwnCRCCount.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTDwnCRCCount.setDescription("Downstream count of cyclical error correction (CRC) events reported by the CPE for the DMT card only. This object is instantiated for the CAP card.")
_LineDMTUpCRCCount_Type = Counter32
_LineDMTUpCRCCount_Object = MibTableColumn
lineDMTUpCRCCount = _LineDMTUpCRCCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 7),
    _LineDMTUpCRCCount_Type()
)
lineDMTUpCRCCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTUpCRCCount.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTUpCRCCount.setDescription("Upstream count of cyclical error correction (CRC) events reported by the CO for the DMT card only. This object is instantiated for the CAP card.")
_LineDMTDwnLOSCount_Type = Counter32
_LineDMTDwnLOSCount_Object = MibTableColumn
lineDMTDwnLOSCount = _LineDMTDwnLOSCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 8),
    _LineDMTDwnLOSCount_Type()
)
lineDMTDwnLOSCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTDwnLOSCount.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTDwnLOSCount.setDescription("Downstream count of loss of signal (LOS) events reported by the CPE for the DMT card only. This object is instantiated for the CAP card.")
_LineDMTUpLOSCount_Type = Counter32
_LineDMTUpLOSCount_Object = MibTableColumn
lineDMTUpLOSCount = _LineDMTUpLOSCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 9),
    _LineDMTUpLOSCount_Type()
)
lineDMTUpLOSCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTUpLOSCount.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTUpLOSCount.setDescription("Upstream count of loss of signal (LOS) events reported by the CO for the DMT card only. This object is instantiated for the CAP card.")
_LineDMTDwnSEFCount_Type = Counter32
_LineDMTDwnSEFCount_Object = MibTableColumn
lineDMTDwnSEFCount = _LineDMTDwnSEFCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 10),
    _LineDMTDwnSEFCount_Type()
)
lineDMTDwnSEFCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTDwnSEFCount.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTDwnSEFCount.setDescription("Downstream count of severly errored frame (SEF) events reported by the CPE for the DMT card only. This object is instantiated for the CAP card.")
_LineDMTUpRDICount_Type = Counter32
_LineDMTUpRDICount_Object = MibTableColumn
lineDMTUpRDICount = _LineDMTUpRDICount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 2, 1, 11),
    _LineDMTUpRDICount_Type()
)
lineDMTUpRDICount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineDMTUpRDICount.setStatus("current")
if mibBuilder.loadTexts:
    lineDMTUpRDICount.setDescription("Upstream count of remote defect indication (RDI) events reported by the CO for the DMT card only. This object is instantiated for the CAP card.")
_LineTestTable_Object = MibTable
lineTestTable = _LineTestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3)
)
if mibBuilder.loadTexts:
    lineTestTable.setStatus("current")
if mibBuilder.loadTexts:
    lineTestTable.setDescription("The Line test table contains the line test parameters per subscriber line. It controls access to the testing capabilities at the subscriber line level. This table contains an entry per subscriber line.")
_LineTestEntry_Object = MibTableRow
lineTestEntry = _LineTestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3, 1)
)
lineTestEntry.setIndexNames(
    (0, "CISCO-6200-MIB", "slotID"),
    (0, "CISCO-6200-MIB", "portID"),
)
if mibBuilder.loadTexts:
    lineTestEntry.setStatus("current")
if mibBuilder.loadTexts:
    lineTestEntry.setDescription("The entry describes the fields supported by the line test table.")


class _LineTestTrigger_Type(Integer32):
    """Custom type lineTestTrigger based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("stop", 1),
          ("start", 2),
          ("clear", 3))
    )


_LineTestTrigger_Type.__name__ = "Integer32"
_LineTestTrigger_Object = MibTableColumn
lineTestTrigger = _LineTestTrigger_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3, 1, 1),
    _LineTestTrigger_Type()
)
lineTestTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineTestTrigger.setStatus("current")
if mibBuilder.loadTexts:
    lineTestTrigger.setDescription("Starts or stops (aborts) a test in progress. The agent will only start a new test, if no test is active on the targeted port. The user must set lineTestTimeIntvl to an appropriate value before starting test by setting this parameter to start. The System resets the value back to stop when the test completes. This parameter value affects lineTestStatus as following: value current lineTestStatus new lineTestStatus ----- ---------------------- ------------------ start inactive/pass/fail/ active aborted stop active aborted clear pass/fail/aborted inactive The rest of the combinations will result in error. Starting of the test may fail due to a line test already in progress on the selected subscriber line. Agent updates lineTestStartTime, when it accepts the line test. Agent updates lineTestCmplTime, when the test completes or when user aborts the test. Stopping a test resets lineTestUpBitErrRate and lineTestDwnBitErrRate. Clearing a test resets lineTestStartTime, lineTestCmplTime, lineTestUpBitErrRate, and lineTestDwnBitErrRate to zero. lineTestTimeIntvl and lineTestBitErrRateLimit get set back to their defaults. Finally, lineTestStatus is set to inactive. Line test information only resets when the user sets this parameter to clear, otherwise parameters from the previous run of the test are preserved until system is rebooted. All of the parameters are initialized on reboot.")
_LineTestType_Type = TestType
_LineTestType_Object = MibTableColumn
lineTestType = _LineTestType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3, 1, 2),
    _LineTestType_Type()
)
lineTestType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineTestType.setStatus("current")
if mibBuilder.loadTexts:
    lineTestType.setDescription("The type of the test to be performed. If capHardware test is selected, time interval is determined by the system. Both the test types are destructive: affects the service on that line. The agent will only change lineTestType, if no test is active on the targeted port. For DMT cards, the DMTLocalTest is available. It is a destructive test that affects service on that line.")


class _LineTestTimeIntvl_Type(Integer32):
    """Custom type lineTestTimeIntvl based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60),
    )


_LineTestTimeIntvl_Type.__name__ = "Integer32"
_LineTestTimeIntvl_Object = MibTableColumn
lineTestTimeIntvl = _LineTestTimeIntvl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3, 1, 3),
    _LineTestTimeIntvl_Type()
)
lineTestTimeIntvl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineTestTimeIntvl.setStatus("current")
if mibBuilder.loadTexts:
    lineTestTimeIntvl.setUnits("minutes")
if mibBuilder.loadTexts:
    lineTestTimeIntvl.setDescription("Time interval in minutes between 0 - 60 minutes. This parameter is only meaningful, if test type is the line quality test. Default value is 30 minutes. The agent will only change lineTestTimeIntvl, if no test is active on the targeted port.")
_LineTestStatus_Type = TestStatus
_LineTestStatus_Object = MibTableColumn
lineTestStatus = _LineTestStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3, 1, 4),
    _LineTestStatus_Type()
)
lineTestStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineTestStatus.setStatus("current")
if mibBuilder.loadTexts:
    lineTestStatus.setDescription("System changes values for this variable based on trigger value as well as based on system reported result. When test completes, system compares lineTestDwnBitErrRate and lineTestUpBitErrRate to lineTestBitErrRateLimit in order to determine whether the line test failed or passed. Agent sets this variable based on this comparison.")
_LineTestDwnBitErrRate_Type = Integer32
_LineTestDwnBitErrRate_Object = MibTableColumn
lineTestDwnBitErrRate = _LineTestDwnBitErrRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3, 1, 5),
    _LineTestDwnBitErrRate_Type()
)
lineTestDwnBitErrRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineTestDwnBitErrRate.setStatus("current")
if mibBuilder.loadTexts:
    lineTestDwnBitErrRate.setDescription("This is positive integer value representing a negative exponent of 10 for the error rate in the downstream direction. It is only meaningful when the line quality test is done on the affected subscriber line. It is compared against lineTestBitErrRateLimit to determine lineTestStatus value when the line quality test completes. This value is interpreted as following: < 10-7 - Bad line quality 10-7 - Acceptable line quality > 10-7 - Better line quality")
_LineTestUpBitErrRate_Type = Integer32
_LineTestUpBitErrRate_Object = MibTableColumn
lineTestUpBitErrRate = _LineTestUpBitErrRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3, 1, 6),
    _LineTestUpBitErrRate_Type()
)
lineTestUpBitErrRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineTestUpBitErrRate.setStatus("current")
if mibBuilder.loadTexts:
    lineTestUpBitErrRate.setDescription("This is positive integer value representing a negative exponent of 10 for the error rate in the upstream direction. It is only meaningful when the line quality test is done on the affected subscriber line. It is compared against lineTestBitErrRateLimit to determine lineTestStatus value when the line quality test completes. This value is interpreted as following: < 10-7 - Bad line quality 10-7 - Acceptable line quality > 10-7 - Better line quality")
_LineTestStartTime_Type = DateAndTime
_LineTestStartTime_Object = MibTableColumn
lineTestStartTime = _LineTestStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3, 1, 7),
    _LineTestStartTime_Type()
)
lineTestStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineTestStartTime.setStatus("current")
if mibBuilder.loadTexts:
    lineTestStartTime.setDescription("Time stamp in displayable format. This is the time when the system starts the requested test.")
_LineTestCmplTime_Type = DateAndTime
_LineTestCmplTime_Object = MibTableColumn
lineTestCmplTime = _LineTestCmplTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3, 1, 8),
    _LineTestCmplTime_Type()
)
lineTestCmplTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineTestCmplTime.setStatus("current")
if mibBuilder.loadTexts:
    lineTestCmplTime.setDescription("Time stamp in displayable format. This is the time when the system completes the requested test or when the user aborts the test.")


class _LineTestBitErrRateLimit_Type(Integer32):
    """Custom type lineTestBitErrRateLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3, 10),
    )


_LineTestBitErrRateLimit_Type.__name__ = "Integer32"
_LineTestBitErrRateLimit_Object = MibTableColumn
lineTestBitErrRateLimit = _LineTestBitErrRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 4, 3, 1, 9),
    _LineTestBitErrRateLimit_Type()
)
lineTestBitErrRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineTestBitErrRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    lineTestBitErrRateLimit.setDescription("This is a positive integer representing a negative exponent of 10. It represents bit error rate limit allowed for the subscriber line quality test. The system compares the bit error rates reported at the end of line quality test to this limit to determine line quality. Allowable error rates are between 10-3 and 10-10. The agent will only change lineTestBitErrRateLimit, if no test is active on the targeted port.")
_C62Subscriber_ObjectIdentity = ObjectIdentity
c62Subscriber = _C62Subscriber_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 5)
)
_SubscriberTable_Object = MibTable
subscriberTable = _SubscriberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 5, 1)
)
if mibBuilder.loadTexts:
    subscriberTable.setStatus("current")
if mibBuilder.loadTexts:
    subscriberTable.setDescription("The subscriber table contains configuration information per subscriber line. Non-assigned entries are identified by NULL string for the subscriber name. It contains provisionable information such as subscriber name, line rate and subscriber line state.. The subscriber provisioning request may fail, if the targeted subscriber line is under test. Changes to the subscriber information are temporary until user actually requests save operation through systemSaveCnfg. Only at that point system writes information in the NVRAM storage and information becomes permanent.")
_SubscriberEntry_Object = MibTableRow
subscriberEntry = _SubscriberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 5, 1, 1)
)
subscriberEntry.setIndexNames(
    (0, "CISCO-6200-MIB", "slotID"),
    (0, "CISCO-6200-MIB", "portID"),
)
if mibBuilder.loadTexts:
    subscriberEntry.setStatus("current")
if mibBuilder.loadTexts:
    subscriberEntry.setDescription("The entry describes the fields being supported by the subscriber table.")


class _SubscriberName_Type(DisplayString):
    """Custom type subscriberName based on DisplayString"""
    defaultValue = OctetString("DSL<slotID>/<portID>")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 24),
    )


_SubscriberName_Type.__name__ = "DisplayString"
_SubscriberName_Object = MibTableColumn
subscriberName = _SubscriberName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 5, 1, 1, 1),
    _SubscriberName_Type()
)
subscriberName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    subscriberName.setStatus("current")
if mibBuilder.loadTexts:
    subscriberName.setDescription("The subscriber Id, free format string field. First character can not be a space. Set this field to NULL string to delete a subscriber entry from the database. The delete operation will also disable the affected subscriber line. The system resets all the subscriber information such as subscriberUpLineRate, subscriberDwnLineRate, and subscriberLineState to default values on the delete or for non assigned entries.")
_SubscriberUpLineRate_Type = Integer32
_SubscriberUpLineRate_Object = MibTableColumn
subscriberUpLineRate = _SubscriberUpLineRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 5, 1, 1, 2),
    _SubscriberUpLineRate_Type()
)
subscriberUpLineRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    subscriberUpLineRate.setStatus("current")
if mibBuilder.loadTexts:
    subscriberUpLineRate.setUnits("kbps")
if mibBuilder.loadTexts:
    subscriberUpLineRate.setDescription("Desired maximum line rate. Actual rate may be lower following training sequence to acquire that rate. Refer to system features document for valid range. When this value is set to -1, system automatically adapts to maximum available rate. Following are the possible rates in kbps the CAP card: 1088, 952, 816, 680, 544, 408, 272 and 91. For the DMT card, the rates range from 64 Kbps to 1024 Kbps in increments of 32 Kbps.")
_SubscriberDwnLineRate_Type = Integer32
_SubscriberDwnLineRate_Object = MibTableColumn
subscriberDwnLineRate = _SubscriberDwnLineRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 5, 1, 1, 3),
    _SubscriberDwnLineRate_Type()
)
subscriberDwnLineRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    subscriberDwnLineRate.setStatus("current")
if mibBuilder.loadTexts:
    subscriberDwnLineRate.setUnits("kbps")
if mibBuilder.loadTexts:
    subscriberDwnLineRate.setDescription("Desired maximum line rate. Actual rate may be lower following training sequence to acquire that rate. Refer to system features document for valid range. When this value is set to -1, system automatically adapts to maximum possible rate. Following are the possible rates in kbps for the CAP card: 7168, 6272, 4480, 2688, 2560, 2240, 1920, 1600, 1280, 960 and 640. For the DMT card, the rates range from 64 Kbps to 8168 Kbps in increments of 32 Kbps.")


class _SubscriberLineState_Type(InterfaceStatus):
    """Custom type subscriberLineState based on InterfaceStatus"""
    defaultValue = 2


_SubscriberLineState_Type.__name__ = "InterfaceStatus"
_SubscriberLineState_Object = MibTableColumn
subscriberLineState = _SubscriberLineState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 5, 1, 1, 4),
    _SubscriberLineState_Type()
)
subscriberLineState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    subscriberLineState.setStatus("current")
if mibBuilder.loadTexts:
    subscriberLineState.setDescription("This parameter reflects current state of the subscriber line. It allows targeted subscriber line to be enabled or disabled. Disabling the line cuts off services to the affected subscriber. All the empty lines are disabled by the system. User deletion, by setting subscriberName to NULL, also results in disabling of the line.")


class _SubscriberDMTLOSConfig_Type(InterfaceStatus):
    """Custom type subscriberDMTLOSConfig based on InterfaceStatus"""
    defaultValue = 2


_SubscriberDMTLOSConfig_Type.__name__ = "InterfaceStatus"
_SubscriberDMTLOSConfig_Object = MibTableColumn
subscriberDMTLOSConfig = _SubscriberDMTLOSConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 1, 5, 1, 1, 5),
    _SubscriberDMTLOSConfig_Type()
)
subscriberDMTLOSConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    subscriberDMTLOSConfig.setStatus("current")
if mibBuilder.loadTexts:
    subscriberDMTLOSConfig.setDescription("This value determines whether or not the LOS condition on the subscriber line generates a minor alarm. By default, this value is set to disabled which means that an alarm is not generated when LOS is detected on the subscriber line.")
_CiscoC6200MIBConformance_ObjectIdentity = ObjectIdentity
ciscoC6200MIBConformance = _CiscoC6200MIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2)
)
_CiscoC6200MIBCompliances_ObjectIdentity = ObjectIdentity
ciscoC6200MIBCompliances = _CiscoC6200MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 1)
)
_CiscoC6200MIBGroups_ObjectIdentity = ObjectIdentity
ciscoC6200MIBGroups = _CiscoC6200MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2)
)

# Managed Objects groups

ciscoC6200SystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 1)
)
ciscoC6200SystemGroup.setObjects(
      *(("CISCO-6200-MIB", "systemType"),
        ("CISCO-6200-MIB", "systemAlarmLevel"),
        ("CISCO-6200-MIB", "systemAlarmLevelChngCounter"),
        ("CISCO-6200-MIB", "systemReset"),
        ("CISCO-6200-MIB", "systemSaveCnfg"),
        ("CISCO-6200-MIB", "systemProvChngCounter"),
        ("CISCO-6200-MIB", "systemHClockAlarmLevel"),
        ("CISCO-6200-MIB", "systemFanAlarmLevel"),
        ("CISCO-6200-MIB", "systemTemperatureAlarmLevel"),
        ("CISCO-6200-MIB", "systemACO"))
)
if mibBuilder.loadTexts:
    ciscoC6200SystemGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoC6200SystemGroup.setDescription("System-level information for a C6200 device.")

ciscoC6200SlotGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 2)
)
ciscoC6200SlotGroup.setObjects(
      *(("CISCO-6200-MIB", "slotType"),
        ("CISCO-6200-MIB", "slotStatus"),
        ("CISCO-6200-MIB", "slotSwVersion"),
        ("CISCO-6200-MIB", "slotAlarmLevelChngCounter"),
        ("CISCO-6200-MIB", "slotCnfType"),
        ("CISCO-6200-MIB", "slotSubscriberChngCounter"),
        ("CISCO-6200-MIB", "slotAlarmLevel"))
)
if mibBuilder.loadTexts:
    ciscoC6200SlotGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoC6200SlotGroup.setDescription("Slot-level information for a C6200 device.")

ciscoC6200oCIGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 3)
)
ciscoC6200oCIGroup.setObjects(
      *(("CISCO-6200-MIB", "oCIAlarmLevel"),
        ("CISCO-6200-MIB", "oCIEQF"),
        ("CISCO-6200-MIB", "oCILOS"),
        ("CISCO-6200-MIB", "oCILOF"),
        ("CISCO-6200-MIB", "oCILAIS"),
        ("CISCO-6200-MIB", "oCILOP"),
        ("CISCO-6200-MIB", "oCIPAIS"),
        ("CISCO-6200-MIB", "oCISLM"),
        ("CISCO-6200-MIB", "oCILRFI"),
        ("CISCO-6200-MIB", "oCIPRFI"),
        ("CISCO-6200-MIB", "oCILOST"),
        ("CISCO-6200-MIB", "oCILOCD"),
        ("CISCO-6200-MIB", "oCILoopMode"))
)
if mibBuilder.loadTexts:
    ciscoC6200oCIGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoC6200oCIGroup.setDescription("NTC information for a C6200 device.")

ciscoC6200oCIPerfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 4)
)
ciscoC6200oCIPerfGroup.setObjects(
      *(("CISCO-6200-MIB", "oCPTxCellCount"),
        ("CISCO-6200-MIB", "oCPRxCellCount"),
        ("CISCO-6200-MIB", "oCPHecErrCount"))
)
if mibBuilder.loadTexts:
    ciscoC6200oCIPerfGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoC6200oCIPerfGroup.setDescription("NTC performance information for a C6200 device.")

ciscoC6200lineGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 5)
)
ciscoC6200lineGroup.setObjects(
      *(("CISCO-6200-MIB", "lineAlarmLevel"),
        ("CISCO-6200-MIB", "lineDwnSNRMargin"),
        ("CISCO-6200-MIB", "lineDwnLOCD"),
        ("CISCO-6200-MIB", "lineDwnErrSecs"),
        ("CISCO-6200-MIB", "lineDwnLineRate"),
        ("CISCO-6200-MIB", "lineUpSNRMargin"),
        ("CISCO-6200-MIB", "lineUpLOCD"),
        ("CISCO-6200-MIB", "lineUpErrSecs"),
        ("CISCO-6200-MIB", "lineUpLineRate"),
        ("CISCO-6200-MIB", "lineRateAlarm"),
        ("CISCO-6200-MIB", "lineMode"))
)
if mibBuilder.loadTexts:
    ciscoC6200lineGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoC6200lineGroup.setDescription("Line-level information for a C6200 device.")

ciscoC6200linePerfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 6)
)
ciscoC6200linePerfGroup.setObjects(
      *(("CISCO-6200-MIB", "lineTxCellCount"),
        ("CISCO-6200-MIB", "lineRxCellCount"),
        ("CISCO-6200-MIB", "lineHecErrCount"))
)
if mibBuilder.loadTexts:
    ciscoC6200linePerfGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoC6200linePerfGroup.setDescription("Line-level performance information for a C6200 device.")

ciscoC6200lineTestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 7)
)
ciscoC6200lineTestGroup.setObjects(
      *(("CISCO-6200-MIB", "lineTestTrigger"),
        ("CISCO-6200-MIB", "lineTestType"),
        ("CISCO-6200-MIB", "lineTestTimeIntvl"),
        ("CISCO-6200-MIB", "lineTestStatus"),
        ("CISCO-6200-MIB", "lineTestDwnBitErrRate"),
        ("CISCO-6200-MIB", "lineTestUpBitErrRate"),
        ("CISCO-6200-MIB", "lineTestStartTime"),
        ("CISCO-6200-MIB", "lineTestCmplTime"),
        ("CISCO-6200-MIB", "lineTestBitErrRateLimit"))
)
if mibBuilder.loadTexts:
    ciscoC6200lineTestGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoC6200lineTestGroup.setDescription("Line-level test information for a C6200 device.")

ciscoC6200subscriberGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 8)
)
ciscoC6200subscriberGroup.setObjects(
      *(("CISCO-6200-MIB", "subscriberName"),
        ("CISCO-6200-MIB", "subscriberUpLineRate"),
        ("CISCO-6200-MIB", "subscriberDwnLineRate"),
        ("CISCO-6200-MIB", "subscriberLineState"))
)
if mibBuilder.loadTexts:
    ciscoC6200subscriberGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoC6200subscriberGroup.setDescription("Subscriber-level information for a C6200 device.")

ciscoC6200SystemGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 9)
)
ciscoC6200SystemGroup2.setObjects(
      *(("CISCO-6200-MIB", "systemType"),
        ("CISCO-6200-MIB", "systemAlarmLevel"),
        ("CISCO-6200-MIB", "systemAlarmLevelChngCounter"),
        ("CISCO-6200-MIB", "systemReset"),
        ("CISCO-6200-MIB", "systemSaveCnfg"),
        ("CISCO-6200-MIB", "systemProvChngCounter"),
        ("CISCO-6200-MIB", "systemHClockAlarmLevel"),
        ("CISCO-6200-MIB", "systemFanAlarmLevel"),
        ("CISCO-6200-MIB", "systemTemperatureAlarmLevel"),
        ("CISCO-6200-MIB", "systemACO"))
)
if mibBuilder.loadTexts:
    ciscoC6200SystemGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoC6200SystemGroup2.setDescription("System-level information for a C6200 device.")

ciscoC6200SlotGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 10)
)
ciscoC6200SlotGroup2.setObjects(
      *(("CISCO-6200-MIB", "slotType"),
        ("CISCO-6200-MIB", "slotStatus"),
        ("CISCO-6200-MIB", "slotSwVersion"),
        ("CISCO-6200-MIB", "slotAlarmLevelChngCounter"),
        ("CISCO-6200-MIB", "slotCnfType"),
        ("CISCO-6200-MIB", "slotSubscriberChngCounter"),
        ("CISCO-6200-MIB", "slotAlarmLevel"))
)
if mibBuilder.loadTexts:
    ciscoC6200SlotGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoC6200SlotGroup2.setDescription("Slot-level information for a C6200 device.")

ciscoC6200oCIGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 11)
)
ciscoC6200oCIGroup2.setObjects(
      *(("CISCO-6200-MIB", "oCIAlarmLevel"),
        ("CISCO-6200-MIB", "oCIEQF"),
        ("CISCO-6200-MIB", "oCILOS"),
        ("CISCO-6200-MIB", "oCILOF"),
        ("CISCO-6200-MIB", "oCILAIS"),
        ("CISCO-6200-MIB", "oCILOP"),
        ("CISCO-6200-MIB", "oCIPAIS"),
        ("CISCO-6200-MIB", "oCISLM"),
        ("CISCO-6200-MIB", "oCILRFI"),
        ("CISCO-6200-MIB", "oCIPRFI"),
        ("CISCO-6200-MIB", "oCILOST"),
        ("CISCO-6200-MIB", "oCILOCD"),
        ("CISCO-6200-MIB", "oCILoopMode"))
)
if mibBuilder.loadTexts:
    ciscoC6200oCIGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoC6200oCIGroup2.setDescription("NTC information for a C6200 device.")

ciscoC6200oCIPerfGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 12)
)
ciscoC6200oCIPerfGroup2.setObjects(
      *(("CISCO-6200-MIB", "oCPTxCellCount"),
        ("CISCO-6200-MIB", "oCPRxCellCount"),
        ("CISCO-6200-MIB", "oCPHecErrCount"))
)
if mibBuilder.loadTexts:
    ciscoC6200oCIPerfGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoC6200oCIPerfGroup2.setDescription("NTC performance information for a C6200 device.")

ciscoC6200lineGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 13)
)
ciscoC6200lineGroup2.setObjects(
      *(("CISCO-6200-MIB", "lineAlarmLevel"),
        ("CISCO-6200-MIB", "lineDwnSNRMargin"),
        ("CISCO-6200-MIB", "lineDwnErrSecs"),
        ("CISCO-6200-MIB", "lineDwnLineRate"),
        ("CISCO-6200-MIB", "lineUpSNRMargin"),
        ("CISCO-6200-MIB", "lineUpLOCD"),
        ("CISCO-6200-MIB", "lineUpErrSecs"),
        ("CISCO-6200-MIB", "lineUpLineRate"),
        ("CISCO-6200-MIB", "lineRateAlarm"),
        ("CISCO-6200-MIB", "lineMode"),
        ("CISCO-6200-MIB", "lineDMTDwnAttenuation"),
        ("CISCO-6200-MIB", "lineDMTUpAttenuation"),
        ("CISCO-6200-MIB", "lineDMTDwnLPR"),
        ("CISCO-6200-MIB", "lineDMTUpLOS"),
        ("CISCO-6200-MIB", "lineDMTUpLOF"),
        ("CISCO-6200-MIB", "lineDMTLoopback"))
)
if mibBuilder.loadTexts:
    ciscoC6200lineGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoC6200lineGroup2.setDescription("Line-level information for a C6200 device.")

ciscoC6200linePerfGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 14)
)
ciscoC6200linePerfGroup2.setObjects(
      *(("CISCO-6200-MIB", "lineTxCellCount"),
        ("CISCO-6200-MIB", "lineRxCellCount"),
        ("CISCO-6200-MIB", "lineHecErrCount"),
        ("CISCO-6200-MIB", "lineDMTDwnFECCount"),
        ("CISCO-6200-MIB", "lineDMTUpFECCount"),
        ("CISCO-6200-MIB", "lineDMTDwnCRCCount"),
        ("CISCO-6200-MIB", "lineDMTUpCRCCount"),
        ("CISCO-6200-MIB", "lineDMTDwnLOSCount"),
        ("CISCO-6200-MIB", "lineDMTUpLOSCount"),
        ("CISCO-6200-MIB", "lineDMTDwnSEFCount"),
        ("CISCO-6200-MIB", "lineDMTUpRDICount"))
)
if mibBuilder.loadTexts:
    ciscoC6200linePerfGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoC6200linePerfGroup2.setDescription("Line-level performance information for a C6200 device.")

ciscoC6200lineTestGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 15)
)
ciscoC6200lineTestGroup2.setObjects(
      *(("CISCO-6200-MIB", "lineTestTrigger"),
        ("CISCO-6200-MIB", "lineTestType"),
        ("CISCO-6200-MIB", "lineTestTimeIntvl"),
        ("CISCO-6200-MIB", "lineTestStatus"),
        ("CISCO-6200-MIB", "lineTestDwnBitErrRate"),
        ("CISCO-6200-MIB", "lineTestUpBitErrRate"),
        ("CISCO-6200-MIB", "lineTestStartTime"),
        ("CISCO-6200-MIB", "lineTestCmplTime"),
        ("CISCO-6200-MIB", "lineTestBitErrRateLimit"))
)
if mibBuilder.loadTexts:
    ciscoC6200lineTestGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoC6200lineTestGroup2.setDescription("Line-level test information for a C6200 device.")

ciscoC6200subscriberGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 2, 16)
)
ciscoC6200subscriberGroup2.setObjects(
      *(("CISCO-6200-MIB", "subscriberName"),
        ("CISCO-6200-MIB", "subscriberUpLineRate"),
        ("CISCO-6200-MIB", "subscriberDwnLineRate"),
        ("CISCO-6200-MIB", "subscriberLineState"),
        ("CISCO-6200-MIB", "subscriberDMTLOSConfig"))
)
if mibBuilder.loadTexts:
    ciscoC6200subscriberGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoC6200subscriberGroup2.setDescription("Subscriber-level information for a C6200 device.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoC6200MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 1, 1)
)
ciscoC6200MIBCompliance.setObjects(
      *(("CISCO-6200-MIB", "ciscoC6200SystemGroup"),
        ("CISCO-6200-MIB", "ciscoC6200SlotGroup"),
        ("CISCO-6200-MIB", "ciscoC6200oCIGroup"),
        ("CISCO-6200-MIB", "ciscoC6200oCIPerfGroup"),
        ("CISCO-6200-MIB", "ciscoC6200lineGroup"),
        ("CISCO-6200-MIB", "ciscoC6200lineTestGroup"),
        ("CISCO-6200-MIB", "ciscoC6200linePerfGroup"),
        ("CISCO-6200-MIB", "ciscoC6200subscriberGroup"))
)
if mibBuilder.loadTexts:
    ciscoC6200MIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoC6200MIBCompliance.setDescription("The compliance statement for entities which implement the Cisco C6200 MIB. This device-specific MIB will be implemented only by members of the C6200 product line.")

ciscoC6200MIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 26, 2, 1, 2)
)
ciscoC6200MIBCompliance2.setObjects(
      *(("CISCO-6200-MIB", "ciscoC6200SystemGroup2"),
        ("CISCO-6200-MIB", "ciscoC6200SlotGroup2"),
        ("CISCO-6200-MIB", "ciscoC6200oCIGroup2"),
        ("CISCO-6200-MIB", "ciscoC6200oCIPerfGroup2"),
        ("CISCO-6200-MIB", "ciscoC6200lineGroup2"),
        ("CISCO-6200-MIB", "ciscoC6200lineTestGroup2"),
        ("CISCO-6200-MIB", "ciscoC6200linePerfGroup2"),
        ("CISCO-6200-MIB", "ciscoC6200subscriberGroup2"))
)
if mibBuilder.loadTexts:
    ciscoC6200MIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoC6200MIBCompliance2.setDescription("The compliance statement for entities which implement the Cisco C6200 MIB. This device-specific MIB will be implemented only by members of the C6200 product line. This compliance takes effect from IOS Release 11.3(1)DA3.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-6200-MIB",
    **{"C6200CardType": C6200CardType,
       "CommandValue": CommandValue,
       "AlarmLevel": AlarmLevel,
       "InterfaceStatus": InterfaceStatus,
       "TestStatus": TestStatus,
       "TestType": TestType,
       "cisco6200MIB": cisco6200MIB,
       "cisco6200MibObjects": cisco6200MibObjects,
       "c62System": c62System,
       "systemType": systemType,
       "systemAlarmLevel": systemAlarmLevel,
       "systemAlarmLevelChngCounter": systemAlarmLevelChngCounter,
       "systemReset": systemReset,
       "systemSaveCnfg": systemSaveCnfg,
       "systemProvChngCounter": systemProvChngCounter,
       "systemHClockAlarmLevel": systemHClockAlarmLevel,
       "systemFanAlarmLevel": systemFanAlarmLevel,
       "systemTemperatureAlarmLevel": systemTemperatureAlarmLevel,
       "systemACO": systemACO,
       "c62Slot": c62Slot,
       "slotTable": slotTable,
       "slotEntry": slotEntry,
       "slotID": slotID,
       "slotType": slotType,
       "slotStatus": slotStatus,
       "slotSwVersion": slotSwVersion,
       "slotAlarmLevelChngCounter": slotAlarmLevelChngCounter,
       "slotCnfType": slotCnfType,
       "slotSubscriberChngCounter": slotSubscriberChngCounter,
       "slotAlarmLevel": slotAlarmLevel,
       "portID": portID,
       "c62OCInterface": c62OCInterface,
       "oCInterfaceTable": oCInterfaceTable,
       "oCInterfaceEntry": oCInterfaceEntry,
       "oCIAlarmLevel": oCIAlarmLevel,
       "oCIEQF": oCIEQF,
       "oCILOS": oCILOS,
       "oCILOF": oCILOF,
       "oCILAIS": oCILAIS,
       "oCILOP": oCILOP,
       "oCIPAIS": oCIPAIS,
       "oCISLM": oCISLM,
       "oCILRFI": oCILRFI,
       "oCIPRFI": oCIPRFI,
       "oCILOST": oCILOST,
       "oCILOCD": oCILOCD,
       "oCILoopMode": oCILoopMode,
       "oCPerfTable": oCPerfTable,
       "oCPerfEntry": oCPerfEntry,
       "oCPTxCellCount": oCPTxCellCount,
       "oCPRxCellCount": oCPRxCellCount,
       "oCPHecErrCount": oCPHecErrCount,
       "c62LineInterface": c62LineInterface,
       "lineInterfaceTable": lineInterfaceTable,
       "lineInterfaceEntry": lineInterfaceEntry,
       "lineAlarmLevel": lineAlarmLevel,
       "lineDwnSNRMargin": lineDwnSNRMargin,
       "lineDwnLOCD": lineDwnLOCD,
       "lineDwnErrSecs": lineDwnErrSecs,
       "lineDwnLineRate": lineDwnLineRate,
       "lineUpSNRMargin": lineUpSNRMargin,
       "lineUpLOCD": lineUpLOCD,
       "lineUpErrSecs": lineUpErrSecs,
       "lineUpLineRate": lineUpLineRate,
       "lineRateAlarm": lineRateAlarm,
       "lineMode": lineMode,
       "lineDMTDwnAttenuation": lineDMTDwnAttenuation,
       "lineDMTUpAttenuation": lineDMTUpAttenuation,
       "lineDMTDwnLPR": lineDMTDwnLPR,
       "lineDMTUpLOS": lineDMTUpLOS,
       "lineDMTUpLOF": lineDMTUpLOF,
       "lineDMTLoopback": lineDMTLoopback,
       "linePerfTable": linePerfTable,
       "linePerfEntry": linePerfEntry,
       "lineTxCellCount": lineTxCellCount,
       "lineRxCellCount": lineRxCellCount,
       "lineHecErrCount": lineHecErrCount,
       "lineDMTDwnFECCount": lineDMTDwnFECCount,
       "lineDMTUpFECCount": lineDMTUpFECCount,
       "lineDMTDwnCRCCount": lineDMTDwnCRCCount,
       "lineDMTUpCRCCount": lineDMTUpCRCCount,
       "lineDMTDwnLOSCount": lineDMTDwnLOSCount,
       "lineDMTUpLOSCount": lineDMTUpLOSCount,
       "lineDMTDwnSEFCount": lineDMTDwnSEFCount,
       "lineDMTUpRDICount": lineDMTUpRDICount,
       "lineTestTable": lineTestTable,
       "lineTestEntry": lineTestEntry,
       "lineTestTrigger": lineTestTrigger,
       "lineTestType": lineTestType,
       "lineTestTimeIntvl": lineTestTimeIntvl,
       "lineTestStatus": lineTestStatus,
       "lineTestDwnBitErrRate": lineTestDwnBitErrRate,
       "lineTestUpBitErrRate": lineTestUpBitErrRate,
       "lineTestStartTime": lineTestStartTime,
       "lineTestCmplTime": lineTestCmplTime,
       "lineTestBitErrRateLimit": lineTestBitErrRateLimit,
       "c62Subscriber": c62Subscriber,
       "subscriberTable": subscriberTable,
       "subscriberEntry": subscriberEntry,
       "subscriberName": subscriberName,
       "subscriberUpLineRate": subscriberUpLineRate,
       "subscriberDwnLineRate": subscriberDwnLineRate,
       "subscriberLineState": subscriberLineState,
       "subscriberDMTLOSConfig": subscriberDMTLOSConfig,
       "ciscoC6200MIBConformance": ciscoC6200MIBConformance,
       "ciscoC6200MIBCompliances": ciscoC6200MIBCompliances,
       "ciscoC6200MIBCompliance": ciscoC6200MIBCompliance,
       "ciscoC6200MIBCompliance2": ciscoC6200MIBCompliance2,
       "ciscoC6200MIBGroups": ciscoC6200MIBGroups,
       "ciscoC6200SystemGroup": ciscoC6200SystemGroup,
       "ciscoC6200SlotGroup": ciscoC6200SlotGroup,
       "ciscoC6200oCIGroup": ciscoC6200oCIGroup,
       "ciscoC6200oCIPerfGroup": ciscoC6200oCIPerfGroup,
       "ciscoC6200lineGroup": ciscoC6200lineGroup,
       "ciscoC6200linePerfGroup": ciscoC6200linePerfGroup,
       "ciscoC6200lineTestGroup": ciscoC6200lineTestGroup,
       "ciscoC6200subscriberGroup": ciscoC6200subscriberGroup,
       "ciscoC6200SystemGroup2": ciscoC6200SystemGroup2,
       "ciscoC6200SlotGroup2": ciscoC6200SlotGroup2,
       "ciscoC6200oCIGroup2": ciscoC6200oCIGroup2,
       "ciscoC6200oCIPerfGroup2": ciscoC6200oCIPerfGroup2,
       "ciscoC6200lineGroup2": ciscoC6200lineGroup2,
       "ciscoC6200linePerfGroup2": ciscoC6200linePerfGroup2,
       "ciscoC6200lineTestGroup2": ciscoC6200lineTestGroup2,
       "ciscoC6200subscriberGroup2": ciscoC6200subscriberGroup2}
)
