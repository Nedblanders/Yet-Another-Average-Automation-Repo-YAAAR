# SNMP MIB module (CISCO-ENTITY-SENSOR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-SENSOR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:58 2026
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

entitySensorMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 91)
)
if mibBuilder.loadTexts:
    entitySensorMIB.setRevisions(
        ("2020-09-22 00:00",
         "2002-09-18 00:00",
         "2000-06-20 00:00")
    )
if mibBuilder.loadTexts:
    entitySensorMIB.setLastUpdated("202009220000Z")
if mibBuilder.loadTexts:
    entitySensorMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    entitySensorMIB.setContactInfo("Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 408 526 4000 E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    entitySensorMIB.setDescription("The CISCO-ENTITY-SENSOR-MIB is used to monitor the values of sensors in the Entity-MIB (RFC 2037) entPhysicalTable.")


# Types definitions


# TEXTUAL-CONVENTIONS



class SensorDataType(TextualConvention, Integer32):
    status = "current"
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
              13)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("unknown", 2),
          ("voltsAC", 3),
          ("voltsDC", 4),
          ("amperes", 5),
          ("watts", 6),
          ("hertz", 7),
          ("celsius", 8),
          ("percentRH", 9),
          ("rpm", 10),
          ("cmm", 11),
          ("truthvalue", 12),
          ("specialEnum", 13))
    )

    if mibBuilder.loadTexts:
        description = "sensor measurement data types. valid values are: other(1): a measure other than those listed below unknown(2): unknown measurement, or arbitrary, relative numbers voltsAC(3): electric potential voltsDC(4): electric potential amperes(5): electric current watts(6): power hertz(7): frequency celsius(8): temperature percentRH(9): percent relative humidity rpm(10): shaft revolutions per minute cmm(11),: cubic meters per minute (airflow) truthvalue(12): value takes { true(1), false(2) } specialEnum(13): value takes user defined enumerated values "


class SensorDataScale(TextualConvention, Integer32):
    status = "current"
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
              17)
        )
    )
    namedValues = NamedValues(
        *(("yocto", 1),
          ("zepto", 2),
          ("atto", 3),
          ("femto", 4),
          ("pico", 5),
          ("nano", 6),
          ("micro", 7),
          ("milli", 8),
          ("units", 9),
          ("kilo", 10),
          ("mega", 11),
          ("giga", 12),
          ("tera", 13),
          ("exa", 14),
          ("peta", 15),
          ("zetta", 16),
          ("yotta", 17))
    )

    if mibBuilder.loadTexts:
        description = "International System of Units (SI) prefixes."


class SensorPrecision(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-8, 9),
    )

    if mibBuilder.loadTexts:
        description = "When in the range 1 to 9, SensorPrecision is the number of decimal places in the fractional part of a SensorValue fixed-point number. When in the range -8 to -1, SensorPrecision is the number of accurate digits in a SensorValue fixed-point number. SensorPrecision is 0 for non-fixed-point numbers. Agent implementors must choose a value for SensorPrecision so that the precision and accuracy of a SensorValue is correctly indicated. For example, a temperature sensor that can measure 0o to 100o C in 0.1o increments, +/- 0.05o, would have a SensorPrecision of 1, a SensorDataScale of units(0), and a SensorValue ranging from 0 to 1000. The SensorValue would be interpreted as (degrees C * 10). If that temperature sensor's precision were 0.1o but its accuracy were only +/- 0.5o, then the SensorPrecision would be 0. The SensorValue would be interpreted as degrees C. Another example: a fan rotation speed sensor that measures RPM from 0 to 10,000 in 100 RPM increments, with an accuracy of +50/-37 RPM, would have a SensorPrecision of -2, a SensorDataScale of units(9), and a SensorValue ranging from 0 to 10000. The 10s and 1s digits of SensorValue would always be 0. "


class SensorValue(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1000000000, 1000000000),
    )

    if mibBuilder.loadTexts:
        description = "For sensors that measure voltsAC, voltsDC, amperes, watts, hertz, celsius, cmm this item is a fixed point number ranging from -999,999,999 to +999,999,999. Use the value -1000000000 to indicate underflow. Use the value +1000000000 to indicate overflow. Use SensorPrecision to indicate how many fractional digits the SensorValue has. For sensors that measure percentRH, this item is a number ranging from 0 to 100. For sensors that measure rpm, this item can take only nonnegative values, 0..999999999. For sensors of type truthvalue, this item can take only two values: true(1), false(2). For sensors of type specialEnum, this item can take any value in the range (-1000000000..1000000000), but the meaning of each value is specific to the sensor. For sensors of type other and unknown, this item can take any value in the range (-1000000000..1000000000), but the meaning of the values are specific to the sensor. Use Entity-MIB entPhysicalTable.entPhysicalVendorType to learn about the sensor type. "


class SensorStatus(TextualConvention, Integer32):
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
        *(("ok", 1),
          ("unavailable", 2),
          ("nonoperational", 3))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the operational status of the sensor. ok(1) means the agent can read the sensor value. unavailable(2) means that the agent presently can not report the sensor value. nonoperational(3) means that the agent believes the sensor is broken. The sensor could have a hard failure (disconnected wire), or a soft failure such as out-of-range, jittery, or wildly fluctuating readings. "


class SensorValueUpdateRate(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 999999999),
    )

    if mibBuilder.loadTexts:
        description = "Indicates the interval in seconds between updates to the sensor's value. The value zero indicates: - the sensor value is updated on demand (when polled by the agent for a get-request), - or when the sensor value changes (event-driven), - or the agent does not know the rate "


class SensorThresholdSeverity(TextualConvention, Integer32):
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


class SensorThresholdRelation(TextualConvention, Integer32):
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
        description = "sensor threshold relational operator types. valid values are: lessThan(1): if the sensor value is less than the threshold value lessOrEqual(2): if the sensor value is less than or equal to the threshold value greaterThan(3): if the sensor value is greater than the threshold value greaterOrEqual(4): if the sensor value is greater than or equal to the threshold value equalTo(5): if the sensor value is equal to the threshold value notEqualTo(6): if the sensor value is not equal to the threshold value "


# MIB Managed Objects in the order of their OIDs

_EntitySensorMIBObjects_ObjectIdentity = ObjectIdentity
entitySensorMIBObjects = _EntitySensorMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1)
)
_EntSensorValues_ObjectIdentity = ObjectIdentity
entSensorValues = _EntSensorValues_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1)
)
_EntSensorValueTable_Object = MibTable
entSensorValueTable = _EntSensorValueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1, 1)
)
if mibBuilder.loadTexts:
    entSensorValueTable.setStatus("current")
if mibBuilder.loadTexts:
    entSensorValueTable.setDescription("This table lists the type, scale, and present value of a sensor listed in the Entity-MIB entPhysicalTable.")
_EntSensorValueEntry_Object = MibTableRow
entSensorValueEntry = _EntSensorValueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1, 1, 1)
)
entSensorValueEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    entSensorValueEntry.setStatus("current")
if mibBuilder.loadTexts:
    entSensorValueEntry.setDescription("An entSensorValueTable entry describes the present reading of a sensor, the measurement units and scale, and sensor operational status.")
_EntSensorType_Type = SensorDataType
_EntSensorType_Object = MibTableColumn
entSensorType = _EntSensorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1, 1, 1, 1),
    _EntSensorType_Type()
)
entSensorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entSensorType.setStatus("current")
if mibBuilder.loadTexts:
    entSensorType.setDescription("This variable indicates the type of data reported by the entSensorValue. This variable is set by the agent at start-up and the value does not change during operation.")
_EntSensorScale_Type = SensorDataScale
_EntSensorScale_Object = MibTableColumn
entSensorScale = _EntSensorScale_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1, 1, 1, 2),
    _EntSensorScale_Type()
)
entSensorScale.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entSensorScale.setStatus("current")
if mibBuilder.loadTexts:
    entSensorScale.setDescription("This variable indicates the exponent to apply to sensor values reported by entSensorValue. This variable is set by the agent at start-up and the value does not change during operation.")
_EntSensorPrecision_Type = SensorPrecision
_EntSensorPrecision_Object = MibTableColumn
entSensorPrecision = _EntSensorPrecision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1, 1, 1, 3),
    _EntSensorPrecision_Type()
)
entSensorPrecision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entSensorPrecision.setStatus("current")
if mibBuilder.loadTexts:
    entSensorPrecision.setDescription("This variable indicates the number of decimal places of precision in fixed-point sensor values reported by entSensorValue. This variable is set to 0 when entSensorType is not a fixed-point type: voltsAC(1), voltsDC(2), amperes(3), watts(4), hertz(5), celsius(6), or cmm(9). This variable is set by the agent at start-up and the value does not change during operation.")
_EntSensorValue_Type = SensorValue
_EntSensorValue_Object = MibTableColumn
entSensorValue = _EntSensorValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1, 1, 1, 4),
    _EntSensorValue_Type()
)
entSensorValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entSensorValue.setStatus("current")
if mibBuilder.loadTexts:
    entSensorValue.setDescription("This variable reports the most recent measurement seen by the sensor. To correctly display or interpret this variable's value, you must also know entSensorType, entSensorScale, and entSensorPrecision. However, you can compare entSensorValue with the threshold values given in entSensorThresholdTable without any semantic knowledge. ")
_EntSensorStatus_Type = SensorStatus
_EntSensorStatus_Object = MibTableColumn
entSensorStatus = _EntSensorStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1, 1, 1, 5),
    _EntSensorStatus_Type()
)
entSensorStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entSensorStatus.setStatus("current")
if mibBuilder.loadTexts:
    entSensorStatus.setDescription("This variable indicates the present operational status of the sensor.")
_EntSensorValueTimeStamp_Type = TimeStamp
_EntSensorValueTimeStamp_Object = MibTableColumn
entSensorValueTimeStamp = _EntSensorValueTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1, 1, 1, 6),
    _EntSensorValueTimeStamp_Type()
)
entSensorValueTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entSensorValueTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    entSensorValueTimeStamp.setDescription("This variable indicates the age of the value reported by entSensorValue")
_EntSensorValueUpdateRate_Type = SensorValueUpdateRate
_EntSensorValueUpdateRate_Object = MibTableColumn
entSensorValueUpdateRate = _EntSensorValueUpdateRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1, 1, 1, 7),
    _EntSensorValueUpdateRate_Type()
)
entSensorValueUpdateRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entSensorValueUpdateRate.setStatus("current")
if mibBuilder.loadTexts:
    entSensorValueUpdateRate.setUnits("seconds")
if mibBuilder.loadTexts:
    entSensorValueUpdateRate.setDescription("This variable indicates the rate that the agent updates entSensorValue.")


class _EntSensorMeasuredEntity_Type(Integer32):
    """Custom type entSensorMeasuredEntity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_EntSensorMeasuredEntity_Type.__name__ = "Integer32"
_EntSensorMeasuredEntity_Object = MibTableColumn
entSensorMeasuredEntity = _EntSensorMeasuredEntity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 1, 1, 1, 8),
    _EntSensorMeasuredEntity_Type()
)
entSensorMeasuredEntity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entSensorMeasuredEntity.setStatus("current")
if mibBuilder.loadTexts:
    entSensorMeasuredEntity.setDescription("This object identifies the physical entity for which the sensor is taking measurements. For example, for a sensor measuring the voltage output of a power-supply, this object would be the entPhysicalIndex of that power-supply; for a sensor measuring the temperature inside one chassis of a multi-chassis system, this object would be the enPhysicalIndex of that chassis. This object has a value of zero when the physical entity for which the sensor is taking measurements can not be represented by any one row in the entPhysicalTable, or that there is no such physical entity.")
_EntSensorThresholds_ObjectIdentity = ObjectIdentity
entSensorThresholds = _EntSensorThresholds_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 2)
)
_EntSensorThresholdTable_Object = MibTable
entSensorThresholdTable = _EntSensorThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 2, 1)
)
if mibBuilder.loadTexts:
    entSensorThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    entSensorThresholdTable.setDescription("This table lists the threshold severity, relation, and comparison value, for a sensor listed in the Entity-MIB entPhysicalTable.")
_EntSensorThresholdEntry_Object = MibTableRow
entSensorThresholdEntry = _EntSensorThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 2, 1, 1)
)
entSensorThresholdEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-SENSOR-MIB", "entSensorThresholdIndex"),
)
if mibBuilder.loadTexts:
    entSensorThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    entSensorThresholdEntry.setDescription("An entSensorThresholdTable entry describes the thresholds for a sensor: the threshold severity, the threshold value, the relation, and the evaluation of the threshold. Only entities of type sensor(8) are listed in this table. Only pre-configured thresholds are listed in this table. Users can create sensor-value monitoring instruments in different ways, such as RMON alarms, Expression-MIB, etc. Entries are created by the agent at system startup and FRU insertion. Entries are deleted by the agent at FRU removal.")


class _EntSensorThresholdIndex_Type(Integer32):
    """Custom type entSensorThresholdIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99999999),
    )


_EntSensorThresholdIndex_Type.__name__ = "Integer32"
_EntSensorThresholdIndex_Object = MibTableColumn
entSensorThresholdIndex = _EntSensorThresholdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 2, 1, 1, 1),
    _EntSensorThresholdIndex_Type()
)
entSensorThresholdIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    entSensorThresholdIndex.setStatus("current")
if mibBuilder.loadTexts:
    entSensorThresholdIndex.setDescription("An index that uniquely identifies an entry in the entSensorThreshold table. This index permits the same sensor to have several different thresholds.")
_EntSensorThresholdSeverity_Type = SensorThresholdSeverity
_EntSensorThresholdSeverity_Object = MibTableColumn
entSensorThresholdSeverity = _EntSensorThresholdSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 2, 1, 1, 2),
    _EntSensorThresholdSeverity_Type()
)
entSensorThresholdSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    entSensorThresholdSeverity.setStatus("current")
if mibBuilder.loadTexts:
    entSensorThresholdSeverity.setDescription("This variable indicates the severity of this threshold.")
_EntSensorThresholdRelation_Type = SensorThresholdRelation
_EntSensorThresholdRelation_Object = MibTableColumn
entSensorThresholdRelation = _EntSensorThresholdRelation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 2, 1, 1, 3),
    _EntSensorThresholdRelation_Type()
)
entSensorThresholdRelation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    entSensorThresholdRelation.setStatus("current")
if mibBuilder.loadTexts:
    entSensorThresholdRelation.setDescription("This variable indicates the relation between sensor value (entSensorValue) and threshold value (entSensorThresholdValue), required to trigger the alarm. when evaluating the relation, entSensorValue is on the left of entSensorThresholdRelation, entSensorThresholdValue is on the right. in pseudo-code, the evaluation-alarm mechanism is: ... if (entSensorStatus == ok) then if (evaluate(entSensorValue, entSensorThresholdRelation, entSensorThresholdValue)) then if (entSensorThresholdNotificationEnable == true)) then raise_alarm(entSensorThresholdAlarmOID); endif endif endif ... ")
_EntSensorThresholdValue_Type = SensorValue
_EntSensorThresholdValue_Object = MibTableColumn
entSensorThresholdValue = _EntSensorThresholdValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 2, 1, 1, 4),
    _EntSensorThresholdValue_Type()
)
entSensorThresholdValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    entSensorThresholdValue.setStatus("current")
if mibBuilder.loadTexts:
    entSensorThresholdValue.setDescription("This variable indicates the value of the threshold. To correctly display or interpret this variable's value, you must also know entSensorType, entSensorScale, and entSensorPrecision. However, you can directly compare entSensorValue with the threshold values given in entSensorThresholdTable without any semantic knowledge. ")
_EntSensorThresholdEvaluation_Type = TruthValue
_EntSensorThresholdEvaluation_Object = MibTableColumn
entSensorThresholdEvaluation = _EntSensorThresholdEvaluation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 2, 1, 1, 5),
    _EntSensorThresholdEvaluation_Type()
)
entSensorThresholdEvaluation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entSensorThresholdEvaluation.setStatus("current")
if mibBuilder.loadTexts:
    entSensorThresholdEvaluation.setDescription("This variable indicates the result of the most recent evaluation of the threshold. If the threshold condition is true, entSensorThresholdEvaluation is true(1). If the threshold condition is false, entSensorThresholdEvaluation is false(2). Thresholds are evaluated at the rate indicated by entSensorValueUpdateRate. ")
_EntSensorThresholdNotificationEnable_Type = TruthValue
_EntSensorThresholdNotificationEnable_Object = MibTableColumn
entSensorThresholdNotificationEnable = _EntSensorThresholdNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 1, 2, 1, 1, 6),
    _EntSensorThresholdNotificationEnable_Type()
)
entSensorThresholdNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    entSensorThresholdNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    entSensorThresholdNotificationEnable.setDescription("This variable controls generation of entSensorThresholdNotification for this threshold. When this variable is true(1), generation of entSensorThresholdNotification is enabled. When this variable is false(2), generation of entSensorThresholdNotification is disabled. This variable only controls generation of entSensorThresholdNotification. ")
_EntitySensorMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
entitySensorMIBNotificationPrefix = _EntitySensorMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 2)
)
_EntitySensorMIBNotifications_ObjectIdentity = ObjectIdentity
entitySensorMIBNotifications = _EntitySensorMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 2, 0)
)
_EntitySensorMIBConformance_ObjectIdentity = ObjectIdentity
entitySensorMIBConformance = _EntitySensorMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 3)
)
_EntitySensorMIBCompliances_ObjectIdentity = ObjectIdentity
entitySensorMIBCompliances = _EntitySensorMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 3, 1)
)
_EntitySensorMIBGroups_ObjectIdentity = ObjectIdentity
entitySensorMIBGroups = _EntitySensorMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 3, 2)
)

# Managed Objects groups

entitySensorValueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 3, 2, 1)
)
entitySensorValueGroup.setObjects(
      *(("CISCO-ENTITY-SENSOR-MIB", "entSensorType"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorScale"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorPrecision"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorValue"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorStatus"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorValueTimeStamp"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorValueUpdateRate"))
)
if mibBuilder.loadTexts:
    entitySensorValueGroup.setStatus("current")
if mibBuilder.loadTexts:
    entitySensorValueGroup.setDescription("The collection of objects which are used to describe and monitor values of Entity-MIB entPhysicalTable entries of sensors. ")

entitySensorThresholdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 3, 2, 2)
)
entitySensorThresholdGroup.setObjects(
      *(("CISCO-ENTITY-SENSOR-MIB", "entSensorThresholdSeverity"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorThresholdRelation"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorThresholdValue"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorThresholdEvaluation"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorThresholdNotificationEnable"))
)
if mibBuilder.loadTexts:
    entitySensorThresholdGroup.setStatus("current")
if mibBuilder.loadTexts:
    entitySensorThresholdGroup.setDescription("The collection of objects which are used to describe and monitor thresholds for sensors.")


# Notification objects

entSensorThresholdNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 2, 0, 1)
)
entSensorThresholdNotification.setObjects(
      *(("CISCO-ENTITY-SENSOR-MIB", "entSensorThresholdValue"),
        ("CISCO-ENTITY-SENSOR-MIB", "entSensorValue"))
)
if mibBuilder.loadTexts:
    entSensorThresholdNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    entSensorThresholdNotification.setDescription("The sensor value crossed the threshold listed in entSensorThresholdTable. This notification is generated once each time the sensor value crosses the threshold. The agent implementation guarantees prompt, timely evaluation of threshold and generation of this notification. ")


# Notifications groups

entitySensorThresholdNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 3, 2, 3)
)
entitySensorThresholdNotificationGroup.setObjects(
    ("CISCO-ENTITY-SENSOR-MIB", "entSensorThresholdNotification")
)
if mibBuilder.loadTexts:
    entitySensorThresholdNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    entitySensorThresholdNotificationGroup.setDescription("the collection of notifications used for monitoring sensor threshold activity.")


# Agent capabilities


# Module compliance

entitySensorMIBComplianceV01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 3, 1, 1)
)
entitySensorMIBComplianceV01.setObjects(
      *(("CISCO-ENTITY-SENSOR-MIB", "entitySensorValueGroup"),
        ("CISCO-ENTITY-SENSOR-MIB", "entitySensorThresholdGroup"),
        ("CISCO-ENTITY-SENSOR-MIB", "entitySensorThresholdNotificationGroup"))
)
if mibBuilder.loadTexts:
    entitySensorMIBComplianceV01.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    entitySensorMIBComplianceV01.setDescription("An Entity-MIB implementation that lists sensors in its entPhysicalTable must implement this group.")

entitySensorMIBComplianceV02 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 91, 3, 1, 2)
)
entitySensorMIBComplianceV02.setObjects(
      *(("CISCO-ENTITY-SENSOR-MIB", "entitySensorThresholdGroup"),
        ("CISCO-ENTITY-SENSOR-MIB", "entitySensorValueGroup"),
        ("CISCO-ENTITY-SENSOR-MIB", "entitySensorThresholdNotificationGroup"))
)
if mibBuilder.loadTexts:
    entitySensorMIBComplianceV02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    entitySensorMIBComplianceV02.setDescription("An Entity-MIB implementation that lists sensors in its entPhysicalTable must implement this group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-SENSOR-MIB",
    **{"SensorDataType": SensorDataType,
       "SensorDataScale": SensorDataScale,
       "SensorPrecision": SensorPrecision,
       "SensorValue": SensorValue,
       "SensorStatus": SensorStatus,
       "SensorValueUpdateRate": SensorValueUpdateRate,
       "SensorThresholdSeverity": SensorThresholdSeverity,
       "SensorThresholdRelation": SensorThresholdRelation,
       "entitySensorMIB": entitySensorMIB,
       "entitySensorMIBObjects": entitySensorMIBObjects,
       "entSensorValues": entSensorValues,
       "entSensorValueTable": entSensorValueTable,
       "entSensorValueEntry": entSensorValueEntry,
       "entSensorType": entSensorType,
       "entSensorScale": entSensorScale,
       "entSensorPrecision": entSensorPrecision,
       "entSensorValue": entSensorValue,
       "entSensorStatus": entSensorStatus,
       "entSensorValueTimeStamp": entSensorValueTimeStamp,
       "entSensorValueUpdateRate": entSensorValueUpdateRate,
       "entSensorMeasuredEntity": entSensorMeasuredEntity,
       "entSensorThresholds": entSensorThresholds,
       "entSensorThresholdTable": entSensorThresholdTable,
       "entSensorThresholdEntry": entSensorThresholdEntry,
       "entSensorThresholdIndex": entSensorThresholdIndex,
       "entSensorThresholdSeverity": entSensorThresholdSeverity,
       "entSensorThresholdRelation": entSensorThresholdRelation,
       "entSensorThresholdValue": entSensorThresholdValue,
       "entSensorThresholdEvaluation": entSensorThresholdEvaluation,
       "entSensorThresholdNotificationEnable": entSensorThresholdNotificationEnable,
       "entitySensorMIBNotificationPrefix": entitySensorMIBNotificationPrefix,
       "entitySensorMIBNotifications": entitySensorMIBNotifications,
       "entSensorThresholdNotification": entSensorThresholdNotification,
       "entitySensorMIBConformance": entitySensorMIBConformance,
       "entitySensorMIBCompliances": entitySensorMIBCompliances,
       "entitySensorMIBComplianceV01": entitySensorMIBComplianceV01,
       "entitySensorMIBComplianceV02": entitySensorMIBComplianceV02,
       "entitySensorMIBGroups": entitySensorMIBGroups,
       "entitySensorValueGroup": entitySensorValueGroup,
       "entitySensorThresholdGroup": entitySensorThresholdGroup,
       "entitySensorThresholdNotificationGroup": entitySensorThresholdNotificationGroup}
)
