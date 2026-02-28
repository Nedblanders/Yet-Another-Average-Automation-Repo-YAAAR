# SNMP MIB module (CISCO-ENTITY-SENSOR-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-SENSOR-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:49 2026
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

(entPhysicalDescr,
 entPhysicalIndex,
 entPhysicalName) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalDescr",
    "entPhysicalIndex",
    "entPhysicalName")

(EntitySensorValue,
 entPhySensorType,
 entPhySensorValue) = mibBuilder.importSymbols(
    "ENTITY-SENSOR-MIB",
    "EntitySensorValue",
    "entPhySensorType",
    "entPhySensorValue")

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

ciscoEntitySensorExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 745)
)
if mibBuilder.loadTexts:
    ciscoEntitySensorExtMIB.setRevisions(
        ("2010-06-09 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoEntitySensorExtMIB.setLastUpdated("201006100000Z")
if mibBuilder.loadTexts:
    ciscoEntitySensorExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntitySensorExtMIB.setContactInfo("Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 408 526 4000 E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntitySensorExtMIB.setDescription("This MIB is extension to ENTITY-SENSOR-MIB(RFC 3433). This MIB also defines the notifications applicable for sensors reported in ENTITY-MIB(RFC 4133).")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoSensorThresholdSeverity(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              10,
              20,
              30)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("minor", 10),
          ("major", 20),
          ("critical", 30))
    )

    if mibBuilder.loadTexts:
        description = "sensor threshold severity. Valid values are: other(1) : a severity other than those listed below. minor(10) : Minor Problem threshold. major(20) : Major Problem threshold. critical(30): Critical problem threshold. A system might shut down the sensor associated FRU automatically if the sensor value reach the critical problem threshold."


class CiscoSensorThresholdRelation(TextualConvention, Integer32):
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
        *(("lessThan", 1),
          ("lessOrEqual", 2),
          ("greaterThan", 3),
          ("greaterOrEqual", 4),
          ("equalTo", 5),
          ("notEqualTo", 6))
    )

    if mibBuilder.loadTexts:
        description = "sensor threshold relational operator types. valid values are: lessThan(1): if the sensor value is less than the threshold value lessOrEqual(2): if the sensor value is less than or equal to the threshold value greaterThan(3): if the sensor value is greater than the threshold value greaterOrEqual(4): if the sensor value is greater than or equal to the threshold value equalTo(5): if the sensor value is equal to the threshold value notEqualTo(6): if the sensor value is not equal to the threshold value"


# MIB Managed Objects in the order of their OIDs

_CiscoEntitySensorExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoEntitySensorExtMIBNotifs = _CiscoEntitySensorExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 0)
)
_CiscoEntitySensorExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEntitySensorExtMIBObjects = _CiscoEntitySensorExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1)
)
_CeSensorExtThresholdTable_Object = MibTable
ceSensorExtThresholdTable = _CeSensorExtThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1, 1)
)
if mibBuilder.loadTexts:
    ceSensorExtThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    ceSensorExtThresholdTable.setReference("ENTITY-MIB contains definition for entPhysicalTable")
if mibBuilder.loadTexts:
    ceSensorExtThresholdTable.setDescription("This table lists the threshold severity, relation, and comparison value, for a sensor entity listed in entPhysicalTable.")
_CeSensorExtThresholdEntry_Object = MibTableRow
ceSensorExtThresholdEntry = _CeSensorExtThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1, 1, 1)
)
ceSensorExtThresholdEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-SENSOR-EXT-MIB", "ceSensorExtThresholdIndex"),
)
if mibBuilder.loadTexts:
    ceSensorExtThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceSensorExtThresholdEntry.setReference("ENTITY-MIB contains definition for entPhysicalClass")
if mibBuilder.loadTexts:
    ceSensorExtThresholdEntry.setDescription("An ceSensorExtThresholdTable entry describes the thresholds for a sensor: the threshold severity, the threshold value, the relation, and the evaluation of the threshold. Only entities with entPhysicalClass 'sensor' are listed in this table. For non FRU entities the entries are created by the agent at system startup and entries are never deleted by the agent. For FRU entities the entries are created at system startup if FRU is inserted at system startup, else entries are created when FRU is inserted. Entries are deleted by the agent when FRU is removed.")


class _CeSensorExtThresholdIndex_Type(Unsigned32):
    """Custom type ceSensorExtThresholdIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CeSensorExtThresholdIndex_Type.__name__ = "Unsigned32"
_CeSensorExtThresholdIndex_Object = MibTableColumn
ceSensorExtThresholdIndex = _CeSensorExtThresholdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1, 1, 1, 1),
    _CeSensorExtThresholdIndex_Type()
)
ceSensorExtThresholdIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceSensorExtThresholdIndex.setStatus("current")
if mibBuilder.loadTexts:
    ceSensorExtThresholdIndex.setDescription("An index that uniquely identifies an entry in the ceSensorExtThresholdTable. This index permits the same sensor to have several different thresholds.")
_CeSensorExtThresholdSeverity_Type = CiscoSensorThresholdSeverity
_CeSensorExtThresholdSeverity_Object = MibTableColumn
ceSensorExtThresholdSeverity = _CeSensorExtThresholdSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1, 1, 1, 2),
    _CeSensorExtThresholdSeverity_Type()
)
ceSensorExtThresholdSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceSensorExtThresholdSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ceSensorExtThresholdSeverity.setDescription("This object specifies the severity of this threshold.")
_CeSensorExtThresholdRelation_Type = CiscoSensorThresholdRelation
_CeSensorExtThresholdRelation_Object = MibTableColumn
ceSensorExtThresholdRelation = _CeSensorExtThresholdRelation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1, 1, 1, 3),
    _CeSensorExtThresholdRelation_Type()
)
ceSensorExtThresholdRelation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceSensorExtThresholdRelation.setStatus("current")
if mibBuilder.loadTexts:
    ceSensorExtThresholdRelation.setDescription("This object specifies the boolean relation between sensor value (entPhySensorValue) and threshold value (ceSensorExtThresholdValue), required to trigger the alarm. in pseudo-code, the evaluation-alarm mechanism is: ... if (evaluate(entPhySensorValue, ceSensorExtThresholdRelation, ceSensorExtThresholdValue)) then if (((ceSensorExtThresholdNotifEnable == enabled) || (ceSensorExtThresholdNotifEnable == transparent)) && (ceSensorExtThresholdNotifGlobalEnable == enabled)) then raise_alarm(sensor's entPhysicalIndex); endif endif ...")
_CeSensorExtThresholdValue_Type = EntitySensorValue
_CeSensorExtThresholdValue_Object = MibTableColumn
ceSensorExtThresholdValue = _CeSensorExtThresholdValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1, 1, 1, 4),
    _CeSensorExtThresholdValue_Type()
)
ceSensorExtThresholdValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceSensorExtThresholdValue.setStatus("current")
if mibBuilder.loadTexts:
    ceSensorExtThresholdValue.setReference("ENTITY-SENSOR-MIB contains definitions for entPhysSensorScale and entPhySensorPrecision")
if mibBuilder.loadTexts:
    ceSensorExtThresholdValue.setDescription("This object specifies the value of the threshold. The value of objects entPhySensorType, entPhysSensorScale and entPhySensorPrecision for this sensor entity defines how ceSensorExtThresholdValue can be displayed or intepreted by the user. entPhySensorValue can be compared with ceSensorExtThresholdValue without taking care of semantics of both objects.")
_CeSensorExtThresholdEvaluation_Type = TruthValue
_CeSensorExtThresholdEvaluation_Object = MibTableColumn
ceSensorExtThresholdEvaluation = _CeSensorExtThresholdEvaluation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1, 1, 1, 5),
    _CeSensorExtThresholdEvaluation_Type()
)
ceSensorExtThresholdEvaluation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSensorExtThresholdEvaluation.setStatus("current")
if mibBuilder.loadTexts:
    ceSensorExtThresholdEvaluation.setReference("ENTITY-SENSOR-MIB contains definition for entPhySensorValueUpdateRate")
if mibBuilder.loadTexts:
    ceSensorExtThresholdEvaluation.setDescription("This object indicates the result of the most recent evaluation of the threshold. The agent will execute the below 'evaluate' function to generate the notification. 'evaluate' function returns a boolean value. evaluate(entPhySensorValue, ceSensorExtThresholdRelation, ceSensorExtThresholdValue) If evalute function returns true then ceSensorExtThresholdEvaluation is set to 'true' If evaluate function returns false then ceSensorExtThresholdEvaluation is set to 'false'. Thresholds are evaluated at the rate indicated by entPhySensorValueUpdateRate.")


class _CeSensorExtThresholdNotifEnable_Type(Integer32):
    """Custom type ceSensorExtThresholdNotifEnable based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2),
          ("transparent", 3))
    )


_CeSensorExtThresholdNotifEnable_Type.__name__ = "Integer32"
_CeSensorExtThresholdNotifEnable_Object = MibTableColumn
ceSensorExtThresholdNotifEnable = _CeSensorExtThresholdNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1, 1, 1, 6),
    _CeSensorExtThresholdNotifEnable_Type()
)
ceSensorExtThresholdNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceSensorExtThresholdNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceSensorExtThresholdNotifEnable.setDescription("A control object to activate/deactivate ceSensorExtThresholdNotification. This object should hold any of the below values. enabled(1) - The notification is enabled for this entity disabled(2) - The notification is disabled for this entity transparent(3)- The notification is enabled/disabled based on ceSensorExtThresholdNotifGlobalEnable object This object controls generation of ceSensorExtThresholdNotification for this threshold. An exception to this is, if this object is set to 'transparent' then ceSensorExtThresholdNotification for this threshold is controlled by ceSensorExtThresholdNotifGlobalEnable object. This truth table explains how ceSensorExtThresholdNotifEnable is related with ceSensorExtThresholdNotifGlobalEnable to control the ceSensorExtThresholdNotification for this threshold E = enabled, D = Disabled, T = Transparent local_flag = ceSensorExtThresholdNotifEnable global_flag = ceSensorExtThresholdNotifGlobalEnable local_flag global_flag outcome_per_interface --------------------------------------------- E E E E D D D E D D D D T E E T D D")
_CiscoEntSensorExtGlobalObjects_ObjectIdentity = ObjectIdentity
ciscoEntSensorExtGlobalObjects = _CiscoEntSensorExtGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1, 2)
)


class _CeSensorExtThresholdNotifGlobalEnable_Type(Integer32):
    """Custom type ceSensorExtThresholdNotifGlobalEnable based on Integer32"""
    defaultValue = 2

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


_CeSensorExtThresholdNotifGlobalEnable_Type.__name__ = "Integer32"
_CeSensorExtThresholdNotifGlobalEnable_Object = MibScalar
ceSensorExtThresholdNotifGlobalEnable = _CeSensorExtThresholdNotifGlobalEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 1, 2, 1),
    _CeSensorExtThresholdNotifGlobalEnable_Type()
)
ceSensorExtThresholdNotifGlobalEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceSensorExtThresholdNotifGlobalEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceSensorExtThresholdNotifGlobalEnable.setDescription("A control object to activate/deactivate ceSensorExtThresholdNotification. This object should hold any of the below values. enabled(1) - The notification is enabled globally on the device disabled(2)- The notification is disabled globally on the device This object enables the generation of ceSensorExtThresholdNotification globally on the device. If this object value is 'disabled', then no ceSensorExtThresholdNotification will be generated on this device. If this object value is 'enabled', then whether a ceSensorExtThresholdNotification for a threshold will be generated or not depends on the instance value of ceSensorExtThresholdNotifEnable for that threshold.")
_CiscoEntitySensorExtMIBConform_ObjectIdentity = ObjectIdentity
ciscoEntitySensorExtMIBConform = _CiscoEntitySensorExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 2)
)
_CiscoEntSensorExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEntSensorExtMIBCompliances = _CiscoEntSensorExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 2, 1)
)
_CiscoEntSensorExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEntSensorExtMIBGroups = _CiscoEntSensorExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 2, 2)
)

# Managed Objects groups

ciscoEntSensorExtThresholdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 2, 2, 1)
)
ciscoEntSensorExtThresholdGroup.setObjects(
      *(("CISCO-ENTITY-SENSOR-EXT-MIB", "ceSensorExtThresholdSeverity"),
        ("CISCO-ENTITY-SENSOR-EXT-MIB", "ceSensorExtThresholdRelation"),
        ("CISCO-ENTITY-SENSOR-EXT-MIB", "ceSensorExtThresholdValue"),
        ("CISCO-ENTITY-SENSOR-EXT-MIB", "ceSensorExtThresholdEvaluation"),
        ("CISCO-ENTITY-SENSOR-EXT-MIB", "ceSensorExtThresholdNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoEntSensorExtThresholdGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntSensorExtThresholdGroup.setDescription("The collection of objects which are used to describe and monitor thresholds for sensors.")

ciscoEntSensorExtNotificationCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 2, 2, 3)
)
ciscoEntSensorExtNotificationCtrlGroup.setObjects(
    ("CISCO-ENTITY-SENSOR-EXT-MIB", "ceSensorExtThresholdNotifGlobalEnable")
)
if mibBuilder.loadTexts:
    ciscoEntSensorExtNotificationCtrlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntSensorExtNotificationCtrlGroup.setDescription("The collection of objects which provide the global notification control on ceSensorExtThresholdNotification.")


# Notification objects

ceSensorExtThresholdNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 0, 1)
)
ceSensorExtThresholdNotification.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("ENTITY-MIB", "entPhysicalDescr"),
        ("ENTITY-SENSOR-MIB", "entPhySensorValue"),
        ("ENTITY-SENSOR-MIB", "entPhySensorType"),
        ("CISCO-ENTITY-SENSOR-EXT-MIB", "ceSensorExtThresholdValue"))
)
if mibBuilder.loadTexts:
    ceSensorExtThresholdNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceSensorExtThresholdNotification.setDescription("This notification is generated once each time the sensor value crosses the threshold value specified by ceSensorExtThresholdValue object.")


# Notifications groups

ciscoEntSensorExtNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 2, 2, 2)
)
ciscoEntSensorExtNotificationGroup.setObjects(
    ("CISCO-ENTITY-SENSOR-EXT-MIB", "ceSensorExtThresholdNotification")
)
if mibBuilder.loadTexts:
    ciscoEntSensorExtNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntSensorExtNotificationGroup.setDescription("The collection of notifications used for monitoring sensor threshold activity.")


# Agent capabilities


# Module compliance

ciscoEntSensorExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 745, 2, 1, 1)
)
ciscoEntSensorExtMIBCompliance.setObjects(
      *(("CISCO-ENTITY-SENSOR-EXT-MIB", "ciscoEntSensorExtThresholdGroup"),
        ("CISCO-ENTITY-SENSOR-EXT-MIB", "ciscoEntSensorExtNotificationCtrlGroup"),
        ("CISCO-ENTITY-SENSOR-EXT-MIB", "ciscoEntSensorExtNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntSensorExtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntSensorExtMIBCompliance.setDescription("An ENTITY-MIB implementation that adds notification for sensors in the entPhysicalTable must implement this group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-SENSOR-EXT-MIB",
    **{"CiscoSensorThresholdSeverity": CiscoSensorThresholdSeverity,
       "CiscoSensorThresholdRelation": CiscoSensorThresholdRelation,
       "ciscoEntitySensorExtMIB": ciscoEntitySensorExtMIB,
       "ciscoEntitySensorExtMIBNotifs": ciscoEntitySensorExtMIBNotifs,
       "ceSensorExtThresholdNotification": ceSensorExtThresholdNotification,
       "ciscoEntitySensorExtMIBObjects": ciscoEntitySensorExtMIBObjects,
       "ceSensorExtThresholdTable": ceSensorExtThresholdTable,
       "ceSensorExtThresholdEntry": ceSensorExtThresholdEntry,
       "ceSensorExtThresholdIndex": ceSensorExtThresholdIndex,
       "ceSensorExtThresholdSeverity": ceSensorExtThresholdSeverity,
       "ceSensorExtThresholdRelation": ceSensorExtThresholdRelation,
       "ceSensorExtThresholdValue": ceSensorExtThresholdValue,
       "ceSensorExtThresholdEvaluation": ceSensorExtThresholdEvaluation,
       "ceSensorExtThresholdNotifEnable": ceSensorExtThresholdNotifEnable,
       "ciscoEntSensorExtGlobalObjects": ciscoEntSensorExtGlobalObjects,
       "ceSensorExtThresholdNotifGlobalEnable": ceSensorExtThresholdNotifGlobalEnable,
       "ciscoEntitySensorExtMIBConform": ciscoEntitySensorExtMIBConform,
       "ciscoEntSensorExtMIBCompliances": ciscoEntSensorExtMIBCompliances,
       "ciscoEntSensorExtMIBCompliance": ciscoEntSensorExtMIBCompliance,
       "ciscoEntSensorExtMIBGroups": ciscoEntSensorExtMIBGroups,
       "ciscoEntSensorExtThresholdGroup": ciscoEntSensorExtThresholdGroup,
       "ciscoEntSensorExtNotificationGroup": ciscoEntSensorExtNotificationGroup,
       "ciscoEntSensorExtNotificationCtrlGroup": ciscoEntSensorExtNotificationCtrlGroup}
)
