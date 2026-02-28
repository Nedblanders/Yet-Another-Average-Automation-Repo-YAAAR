# SNMP MIB module (CISCO-HC-ALARM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-HC-ALARM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:57 2026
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

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(OwnerString,
 rmonEventGroup) = mibBuilder.importSymbols(
    "RMON-MIB",
    "OwnerString",
    "rmonEventGroup")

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
 VariablePointer) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "VariablePointer")


# MODULE-IDENTITY

ciscoHcAlarmMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 93)
)
if mibBuilder.loadTexts:
    ciscoHcAlarmMIB.setRevisions(
        ("2002-10-05 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoHcAlarmMIB.setLastUpdated("200210050000Z")
if mibBuilder.loadTexts:
    ciscoHcAlarmMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoHcAlarmMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoHcAlarmMIB.setDescription("This module defines Remote Monitoring MIB extensions for High Capacity Alarms.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CHcValueStatus(TextualConvention, Integer32):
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
        *(("valueNotAvailable", 1),
          ("valuePositive", 2),
          ("valueNegative", 3))
    )

    if mibBuilder.loadTexts:
        description = "This data type indicates the validity and sign of the data in associated object instances which represent the absolute value of a high capacity numeric quantity. Such an object may be represented with one or more object instances. An object of type CHcValueStatus MUST be defined within the same structure as the object(s) representing the high capacity absolute value. If the associated object instance(s) representing the high capacity absolute value could not be accessed during the sampling interval, and is therefore invalid, then the associated CHcValueStatus object will contain the value 'valueNotAvailable(1)'. If the associated object instance(s) representing the high capacity absolute value are valid and actual value of the sample is greater than or equal to zero, then the associated CHcValueStatus object will contain the value 'valuePositive(2)'. If the associated object instance(s) representing the high capacity absolute value are valid and the actual value of the sample is less than zero, then the associated CHcValueStatus object will contain the value 'valueNegative(3)'. The associated absolute value should be multiplied by -1 to obtain the true sample value."


# MIB Managed Objects in the order of their OIDs

_CHcAlarmObjects_ObjectIdentity = ObjectIdentity
cHcAlarmObjects = _CHcAlarmObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1)
)
_CHcAlarmControlObjects_ObjectIdentity = ObjectIdentity
cHcAlarmControlObjects = _CHcAlarmControlObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1)
)
_CHcAlarmTable_Object = MibTable
cHcAlarmTable = _CHcAlarmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cHcAlarmTable.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmTable.setDescription("A list of entries for the configuration of high capacity alarms.")
_CHcAlarmEntry_Object = MibTableRow
cHcAlarmEntry = _CHcAlarmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1)
)
cHcAlarmEntry.setIndexNames(
    (0, "CISCO-HC-ALARM-MIB", "cHcAlarmIndex"),
)
if mibBuilder.loadTexts:
    cHcAlarmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmEntry.setDescription("A conceptual row in the cHcAlarmTable. Entries are usually created in this table by management application action, but may also be created by agent action as well.")


class _CHcAlarmIndex_Type(Integer32):
    """Custom type cHcAlarmIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CHcAlarmIndex_Type.__name__ = "Integer32"
_CHcAlarmIndex_Object = MibTableColumn
cHcAlarmIndex = _CHcAlarmIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 1),
    _CHcAlarmIndex_Type()
)
cHcAlarmIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cHcAlarmIndex.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmIndex.setDescription("An arbitrary integer index value used to uniquely identify this high capacity alarm entry.")


class _CHcAlarmInterval_Type(Integer32):
    """Custom type cHcAlarmInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CHcAlarmInterval_Type.__name__ = "Integer32"
_CHcAlarmInterval_Object = MibTableColumn
cHcAlarmInterval = _CHcAlarmInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 2),
    _CHcAlarmInterval_Type()
)
cHcAlarmInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmInterval.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cHcAlarmInterval.setDescription("The interval in seconds over which the data is sampled and compared with the rising and falling thresholds. When setting this variable, care should be taken in the case of deltaValue sampling - the interval should be set short enough that the sampled variable is very unlikely to increase or decrease by more than 2^63 - 1 during a single sampling interval. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")
_CHcAlarmVariable_Type = VariablePointer
_CHcAlarmVariable_Object = MibTableColumn
cHcAlarmVariable = _CHcAlarmVariable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 3),
    _CHcAlarmVariable_Type()
)
cHcAlarmVariable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmVariable.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmVariable.setDescription("The object identifier of the particular variable to be sampled. Only variables that resolve to an ASN.1 primitive type of INTEGER (INTEGER, Integer32, Counter32, Counter64, Gauge, or TimeTicks) may be sampled. Because SNMP access control is articulated entirely in terms of the contents of MIB views, no access control mechanism exists that can restrict the value of this object to identify only those objects that exist in a particular MIB view. Because there is thus no acceptable means of restricting the read access that could be obtained through the alarm mechanism, the probe must only grant write access to this object in those views that have read access to all objects on the probe. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")


class _CHcAlarmSampleType_Type(Integer32):
    """Custom type cHcAlarmSampleType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("absoluteValue", 1),
          ("deltaValue", 2))
    )


_CHcAlarmSampleType_Type.__name__ = "Integer32"
_CHcAlarmSampleType_Object = MibTableColumn
cHcAlarmSampleType = _CHcAlarmSampleType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 4),
    _CHcAlarmSampleType_Type()
)
cHcAlarmSampleType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmSampleType.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmSampleType.setDescription("The method of sampling the selected variable and calculating the value to be compared against the thresholds. If the value of this object is absoluteValue(1), the value of the selected variable will be compared directly with the thresholds at the end of the sampling interval. If the value of this object is deltaValue(2), the value of the selected variable at the last sample will be subtracted from the current value, and the difference compared with the thresholds. If the associated cHcAlarmVariable instance could not be obtained at the previous sample interval, then a delta sample is not possible, and the value of the associated cHcAlarmValueStatus object for this interval will be valueNotAvailable(1). This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")
_CHcAlarmAbsValue_Type = CounterBasedGauge64
_CHcAlarmAbsValue_Object = MibTableColumn
cHcAlarmAbsValue = _CHcAlarmAbsValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 5),
    _CHcAlarmAbsValue_Type()
)
cHcAlarmAbsValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHcAlarmAbsValue.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmAbsValue.setDescription("The absolute value (i.e. unsigned value) of the cHcAlarmVariable statistic during the last sampling period. The value during the current sampling period is not made available until the period is completed. To obtain the true value for this sampling interval, the associated instance of cHcAlarmValueStatus must be checked, and the value of this object adjusted as necessary. If the MIB instance could not be accessed during the sampling interval, then this object will have a value of zero and the associated instance of cHcAlarmValueStatus will be set to 'valueNotAvailable(1)'.")
_CHcAlarmValueStatus_Type = CHcValueStatus
_CHcAlarmValueStatus_Object = MibTableColumn
cHcAlarmValueStatus = _CHcAlarmValueStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 6),
    _CHcAlarmValueStatus_Type()
)
cHcAlarmValueStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHcAlarmValueStatus.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmValueStatus.setDescription("This object indicates the validity and sign of the data for the cHcAlarmAbsValue object, as described in the CHcValueStatus textual convention.")


class _CHcAlarmStartupAlarm_Type(Integer32):
    """Custom type cHcAlarmStartupAlarm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("risingAlarm", 1),
          ("fallingAlarm", 2),
          ("risingOrFallingAlarm", 3))
    )


_CHcAlarmStartupAlarm_Type.__name__ = "Integer32"
_CHcAlarmStartupAlarm_Object = MibTableColumn
cHcAlarmStartupAlarm = _CHcAlarmStartupAlarm_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 7),
    _CHcAlarmStartupAlarm_Type()
)
cHcAlarmStartupAlarm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmStartupAlarm.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmStartupAlarm.setDescription("The alarm that may be sent when this entry is first set to active. If the first sample after this entry becomes active is greater than or equal to the rising threshold and this object is equal to risingAlarm(1) or risingOrFallingAlarm(3), then a single rising alarm will be generated. If the first sample after this entry becomes valid is less than or equal to the falling threshold and this object is equal to fallingAlarm(2) or risingOrFallingAlarm(3), then a single falling alarm will be generated. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")
_CHcAlarmRisingThreshAbsValueLo_Type = Unsigned32
_CHcAlarmRisingThreshAbsValueLo_Object = MibTableColumn
cHcAlarmRisingThreshAbsValueLo = _CHcAlarmRisingThreshAbsValueLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 8),
    _CHcAlarmRisingThreshAbsValueLo_Type()
)
cHcAlarmRisingThreshAbsValueLo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmRisingThreshAbsValueLo.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmRisingThreshAbsValueLo.setDescription("The lower 32 bits of the absolute value for threshold for the sampled statistic. The actual threshold value is determined by the associated instances of the cHcAlarmRisingThreshAbsValueHi and cHcAlarmRisingThresholdValStatus objects, as follows: ABS(threshold) = cHcAlarmRisingThreshAbsValueLo + (cHcAlarmRisingThreshAbsValueHi * 2^^32) The absolute value of the threshold is adjusted as required, as described in the CHcValueStatus textual convention. These three object instances are conceptually combined to represent the rising threshold for this entry. When the current sampled value is greater than or equal to this threshold, and the value at the last sampling interval was less than this threshold, a single event will be generated. A single event will also be generated if the first sample after this entry becomes valid is greater than or equal to this threshold and the associated cHcAlarmStartupAlarm is equal to risingAlarm(1) or risingOrFallingAlarm(3). After a rising event is generated, another such event will not be generated until the sampled value falls below this threshold and reaches the threshold identified by the cHcAlarmFallingThreshAbsValueLo, cHcAlarmFallingThreshAbsValueHi, and cHcAlarmFallingThrsholdValStatus objects. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")
_CHcAlarmRisingThreshAbsValueHi_Type = Unsigned32
_CHcAlarmRisingThreshAbsValueHi_Object = MibTableColumn
cHcAlarmRisingThreshAbsValueHi = _CHcAlarmRisingThreshAbsValueHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 9),
    _CHcAlarmRisingThreshAbsValueHi_Type()
)
cHcAlarmRisingThreshAbsValueHi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmRisingThreshAbsValueHi.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmRisingThreshAbsValueHi.setDescription("The upper 32 bits of the absolute value for threshold for the sampled statistic. The actual threshold value is determined by the associated instances of the cHcAlarmRisingThreshAbsValueLo and cHcAlarmRisingThresholdValStatus objects, as follows: ABS(threshold) = cHcAlarmRisingThreshAbsValueLo + (cHcAlarmRisingThreshAbsValueHi * 2^^32) The absolute value of the threshold is adjusted as required, as described in the CHcValueStatus textual convention. These three object instances are conceptually combined to represent the rising threshold for this entry. When the current sampled value is greater than or equal to this threshold, and the value at the last sampling interval was less than this threshold, a single event will be generated. A single event will also be generated if the first sample after this entry becomes valid is greater than or equal to this threshold and the associated cHcAlarmStartupAlarm is equal to risingAlarm(1) or risingOrFallingAlarm(3). After a rising event is generated, another such event will not be generated until the sampled value falls below this threshold and reaches the threshold identified by the cHcAlarmFallingThreshAbsValueLo, cHcAlarmFallingThreshAbsValueHi, and cHcAlarmFallingThrsholdValStatus objects. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")
_CHcAlarmRisingThresholdValStatus_Type = CHcValueStatus
_CHcAlarmRisingThresholdValStatus_Object = MibTableColumn
cHcAlarmRisingThresholdValStatus = _CHcAlarmRisingThresholdValStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 10),
    _CHcAlarmRisingThresholdValStatus_Type()
)
cHcAlarmRisingThresholdValStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmRisingThresholdValStatus.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmRisingThresholdValStatus.setDescription("This object indicates the sign of the data for the rising threshold, as defined by the cHcAlarmRisingThresAbsValueLo and cHcAlarmRisingThresAbsValueHi objects, as described in the CHcValueStatus textual convention. The enumeration 'valueNotAvailable(1)' is not allowed, and the associated cHcAlarmStatus object cannot be equal to 'active(1)' if this object is set to this value. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")
_CHcAlarmFallingThreshAbsValueLo_Type = Unsigned32
_CHcAlarmFallingThreshAbsValueLo_Object = MibTableColumn
cHcAlarmFallingThreshAbsValueLo = _CHcAlarmFallingThreshAbsValueLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 11),
    _CHcAlarmFallingThreshAbsValueLo_Type()
)
cHcAlarmFallingThreshAbsValueLo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmFallingThreshAbsValueLo.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmFallingThreshAbsValueLo.setDescription("The lower 32 bits of the absolute value for threshold for the sampled statistic. The actual threshold value is determined by the associated instances of the cHcAlarmFallingThreshAbsValueHi and cHcAlarmFallingThrsholdValStatus objects, as follows: ABS(threshold) = cHcAlarmFallingThreshAbsValueLo + (cHcAlarmFallingThreshAbsValueHi * 2^^32) The absolute value of the threshold is adjusted as required, as described in the CHcValueStatus textual convention. These three object instances are conceptually combined to represent the falling threshold for this entry. When the current sampled value is less than or equal to this threshold, and the value at the last sampling interval was greater than this threshold, a single event will be generated. A single event will also be generated if the first sample after this entry becomes valid is less than or equal to this threshold and the associated cHcAlarmStartupAlarm is equal to fallingAlarm(2) or risingOrFallingAlarm(3). After a falling event is generated, another such event will not be generated until the sampled value rises above this threshold and reaches the threshold identified by the cHcAlarmRisingThreshAbsValueLo, cHcAlarmRisingThreshAbsValueHi, and cHcAlarmRisingThresholdValStatus objects. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")
_CHcAlarmFallingThreshAbsValueHi_Type = Unsigned32
_CHcAlarmFallingThreshAbsValueHi_Object = MibTableColumn
cHcAlarmFallingThreshAbsValueHi = _CHcAlarmFallingThreshAbsValueHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 12),
    _CHcAlarmFallingThreshAbsValueHi_Type()
)
cHcAlarmFallingThreshAbsValueHi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmFallingThreshAbsValueHi.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmFallingThreshAbsValueHi.setDescription("The upper 32 bits of the absolute value for threshold for the sampled statistic. The actual threshold value is determined by the associated instances of the cHcAlarmFallingThreshAbsValueLo and cHcAlarmFallingThrsholdValStatus objects, as follows: ABS(threshold) = cHcAlarmFallingThreshAbsValueLo + (cHcAlarmFallingThreshAbsValueHi * 2^^32) The absolute value of the threshold is adjusted as required, as described in the CHcValueStatus textual convention. These three object instances are conceptually combined to represent the falling threshold for this entry. When the current sampled value is less than or equal to this threshold, and the value at the last sampling interval was greater than this threshold, a single event will be generated. A single event will also be generated if the first sample after this entry becomes valid is less than or equal to this threshold and the associated cHcAlarmStartupAlarm is equal to fallingAlarm(2) or risingOrFallingAlarm(3). After a falling event is generated, another such event will not be generated until the sampled value rises above this threshold and reaches the threshold identified by the cHcAlarmRisingThreshAbsValueLo, cHcAlarmRisingThreshAbsValueHi, and cHcAlarmRisingThresholdValStatus objects. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")
_CHcAlarmFallingThrsholdValStatus_Type = CHcValueStatus
_CHcAlarmFallingThrsholdValStatus_Object = MibTableColumn
cHcAlarmFallingThrsholdValStatus = _CHcAlarmFallingThrsholdValStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 13),
    _CHcAlarmFallingThrsholdValStatus_Type()
)
cHcAlarmFallingThrsholdValStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmFallingThrsholdValStatus.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmFallingThrsholdValStatus.setDescription("This object indicates the sign of the data for the falling threshold, as defined by the cHcAlarmFallingThreshAbsValueLo and cHcAlarmFallingThreshAbsValueHi objects, as described in the CHcValueStatus textual convention. The enumeration 'valueNotAvailable(1)' is not allowed, and the associated cHcAlarmStatus object cannot be equal to 'active(1)' if this object is set to this value. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")


class _CHcAlarmRisingEventIndex_Type(Integer32):
    """Custom type cHcAlarmRisingEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CHcAlarmRisingEventIndex_Type.__name__ = "Integer32"
_CHcAlarmRisingEventIndex_Object = MibTableColumn
cHcAlarmRisingEventIndex = _CHcAlarmRisingEventIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 14),
    _CHcAlarmRisingEventIndex_Type()
)
cHcAlarmRisingEventIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmRisingEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmRisingEventIndex.setDescription("The index of the eventEntry that is used when a rising threshold is crossed. The eventEntry identified by a particular value of this index is the same as identified by the same value of the eventIndex object. If there is no corresponding entry in the eventTable, then no association exists. In particular, if this value is zero, no associated event will be generated, as zero is not a valid event index. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")


class _CHcAlarmFallingEventIndex_Type(Integer32):
    """Custom type cHcAlarmFallingEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CHcAlarmFallingEventIndex_Type.__name__ = "Integer32"
_CHcAlarmFallingEventIndex_Object = MibTableColumn
cHcAlarmFallingEventIndex = _CHcAlarmFallingEventIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 15),
    _CHcAlarmFallingEventIndex_Type()
)
cHcAlarmFallingEventIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmFallingEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmFallingEventIndex.setDescription("The index of the eventEntry that is used when a falling threshold is crossed. The eventEntry identified by a particular value of this index is the same as identified by the same value of the eventIndex object. If there is no corresponding entry in the eventTable, then no association exists. In particular, if this value is zero, no associated event will be generated, as zero is not a valid event index. This object may not be modified if the associated cHcAlarmStatus object is equal to active(1).")
_CHcAlarmValueFailedAttempts_Type = Counter32
_CHcAlarmValueFailedAttempts_Object = MibTableColumn
cHcAlarmValueFailedAttempts = _CHcAlarmValueFailedAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 16),
    _CHcAlarmValueFailedAttempts_Type()
)
cHcAlarmValueFailedAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHcAlarmValueFailedAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmValueFailedAttempts.setDescription("The number of times the associated cHcAlarmVariable instance was polled on behalf of this cHcAlarmEntry, (while in the active state) and the value was not available. This counter may experience a discontinuity if the agent restarts, indicated by the value of sysUpTime.")
_CHcAlarmOwner_Type = OwnerString
_CHcAlarmOwner_Object = MibTableColumn
cHcAlarmOwner = _CHcAlarmOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 17),
    _CHcAlarmOwner_Type()
)
cHcAlarmOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmOwner.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_CHcAlarmStorageType_Type = StorageType
_CHcAlarmStorageType_Object = MibTableColumn
cHcAlarmStorageType = _CHcAlarmStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 18),
    _CHcAlarmStorageType_Type()
)
cHcAlarmStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmStorageType.setDescription("The type of non-volatile storage configured for this entry. If this object is equal to 'permanent(4)', then the associated cHcAlarmRisingEventIndex and cHcAlarmFallingEventIndex objects must be writable.")
_CHcAlarmStatus_Type = RowStatus
_CHcAlarmStatus_Object = MibTableColumn
cHcAlarmStatus = _CHcAlarmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 1, 1, 1, 19),
    _CHcAlarmStatus_Type()
)
cHcAlarmStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHcAlarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmStatus.setDescription("The status of this row. An entry MUST NOT exist in the active state unless all objects in the entry have an appropriate value, as described in the description clause for each writable object. The cHcAlarmStatus object may be modified if the associated instance of this object is equal to active(1), notInService(2), or notReady(3). All other writable objects may be modified if the associated instance of this object is equal to notInService(2) or notReady(3).")
_CHcAlarmCapabilitiesObjects_ObjectIdentity = ObjectIdentity
cHcAlarmCapabilitiesObjects = _CHcAlarmCapabilitiesObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 2)
)


class _CHcAlarmCapabilities_Type(Bits):
    """Custom type cHcAlarmCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("cHcAlarmCreation", 0),
          ("cHcAlarmNvStorage", 1))
    )

_CHcAlarmCapabilities_Type.__name__ = "Bits"
_CHcAlarmCapabilities_Object = MibScalar
cHcAlarmCapabilities = _CHcAlarmCapabilities_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 1, 2, 1),
    _CHcAlarmCapabilities_Type()
)
cHcAlarmCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHcAlarmCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmCapabilities.setDescription("An indication of the high capacity alarm capabilities supported by this agent. If the 'cHcAlarmCreation' BIT is set, then this agent allows NMS applications to create entries in the cHcAlarmTable. If the 'cHcAlarmNvStorage' BIT is set, then this agent allows entries in the cHcAlarmTable which will be recreated after a system restart, as controlled by the cHcAlarmStorageType object.")
_CHcAlarmNotifications_ObjectIdentity = ObjectIdentity
cHcAlarmNotifications = _CHcAlarmNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 2)
)
_CHcAlarmNotifPrefix_ObjectIdentity = ObjectIdentity
cHcAlarmNotifPrefix = _CHcAlarmNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 2, 0)
)
_CHcAlarmConformance_ObjectIdentity = ObjectIdentity
cHcAlarmConformance = _CHcAlarmConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 3)
)
_CHcAlarmCompliances_ObjectIdentity = ObjectIdentity
cHcAlarmCompliances = _CHcAlarmCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 3, 1)
)
_CHcAlarmGroups_ObjectIdentity = ObjectIdentity
cHcAlarmGroups = _CHcAlarmGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 3, 2)
)

# Managed Objects groups

cHcAlarmControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 3, 2, 1)
)
cHcAlarmControlGroup.setObjects(
      *(("CISCO-HC-ALARM-MIB", "cHcAlarmInterval"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmVariable"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmSampleType"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmAbsValue"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmValueStatus"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmStartupAlarm"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmRisingThreshAbsValueLo"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmRisingThreshAbsValueHi"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmRisingThresholdValStatus"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmFallingThreshAbsValueLo"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmFallingThreshAbsValueHi"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmFallingThrsholdValStatus"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmRisingEventIndex"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmFallingEventIndex"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmValueFailedAttempts"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmOwner"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmStorageType"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmStatus"))
)
if mibBuilder.loadTexts:
    cHcAlarmControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmControlGroup.setDescription("A collection of objects used to configure entries for high capacity alarm threshold monitoring purposes.")

cHcAlarmCapabilitiesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 3, 2, 2)
)
cHcAlarmCapabilitiesGroup.setObjects(
    ("CISCO-HC-ALARM-MIB", "cHcAlarmCapabilities")
)
if mibBuilder.loadTexts:
    cHcAlarmCapabilitiesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cHcAlarmCapabilitiesGroup.setDescription("A collection of objects used to indicate an agent's high capacity alarm threshold monitoring capabilities.")


# Notification objects

cHcRisingAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 2, 0, 1)
)
cHcRisingAlarm.setObjects(
      *(("CISCO-HC-ALARM-MIB", "cHcAlarmVariable"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmSampleType"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmAbsValue"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmValueStatus"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmRisingThreshAbsValueLo"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmRisingThreshAbsValueHi"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmRisingThresholdValStatus"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmRisingEventIndex"))
)
if mibBuilder.loadTexts:
    cHcRisingAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cHcRisingAlarm.setDescription("The SNMP notification that is generated when a high capacity alarm entry crosses its rising threshold and generates an event that is configured for sending SNMP traps. The cHcAlarmEntry object instances identified in the OBJECTS clause are from the entry that causes this notification to be generated.")

cHcFallingAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 2, 0, 2)
)
cHcFallingAlarm.setObjects(
      *(("CISCO-HC-ALARM-MIB", "cHcAlarmVariable"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmSampleType"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmAbsValue"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmValueStatus"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmFallingThreshAbsValueLo"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmFallingThreshAbsValueHi"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmFallingThrsholdValStatus"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmFallingEventIndex"))
)
if mibBuilder.loadTexts:
    cHcFallingAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cHcFallingAlarm.setDescription("The SNMP notification that is generated when a high capacity alarm entry crosses its falling threshold and generates an event that is configured for sending SNMP traps. The cHcAlarmEntry object instances identified in the OBJECTS clause are from the entry that causes this notification to be generated.")


# Notifications groups

cHcAlarmNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 3, 2, 3)
)
cHcAlarmNotificationsGroup.setObjects(
      *(("CISCO-HC-ALARM-MIB", "cHcRisingAlarm"),
        ("CISCO-HC-ALARM-MIB", "cHcFallingAlarm"))
)
if mibBuilder.loadTexts:
    cHcAlarmNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cHcAlarmNotificationsGroup.setDescription("A collection of notifications to deliver information related to a high capacity rising or falling threshold event to a management application.")


# Agent capabilities


# Module compliance

cHcAlarmCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 93, 3, 1, 1)
)
cHcAlarmCompliance.setObjects(
      *(("CISCO-HC-ALARM-MIB", "cHcAlarmControlGroup"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmCapabilitiesGroup"),
        ("CISCO-HC-ALARM-MIB", "cHcAlarmNotificationsGroup"),
        ("RMON-MIB", "rmonEventGroup"))
)
if mibBuilder.loadTexts:
    cHcAlarmCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cHcAlarmCompliance.setDescription("Describes the requirements for conformance to the High Capacity Alarm MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-HC-ALARM-MIB",
    **{"CHcValueStatus": CHcValueStatus,
       "ciscoHcAlarmMIB": ciscoHcAlarmMIB,
       "cHcAlarmObjects": cHcAlarmObjects,
       "cHcAlarmControlObjects": cHcAlarmControlObjects,
       "cHcAlarmTable": cHcAlarmTable,
       "cHcAlarmEntry": cHcAlarmEntry,
       "cHcAlarmIndex": cHcAlarmIndex,
       "cHcAlarmInterval": cHcAlarmInterval,
       "cHcAlarmVariable": cHcAlarmVariable,
       "cHcAlarmSampleType": cHcAlarmSampleType,
       "cHcAlarmAbsValue": cHcAlarmAbsValue,
       "cHcAlarmValueStatus": cHcAlarmValueStatus,
       "cHcAlarmStartupAlarm": cHcAlarmStartupAlarm,
       "cHcAlarmRisingThreshAbsValueLo": cHcAlarmRisingThreshAbsValueLo,
       "cHcAlarmRisingThreshAbsValueHi": cHcAlarmRisingThreshAbsValueHi,
       "cHcAlarmRisingThresholdValStatus": cHcAlarmRisingThresholdValStatus,
       "cHcAlarmFallingThreshAbsValueLo": cHcAlarmFallingThreshAbsValueLo,
       "cHcAlarmFallingThreshAbsValueHi": cHcAlarmFallingThreshAbsValueHi,
       "cHcAlarmFallingThrsholdValStatus": cHcAlarmFallingThrsholdValStatus,
       "cHcAlarmRisingEventIndex": cHcAlarmRisingEventIndex,
       "cHcAlarmFallingEventIndex": cHcAlarmFallingEventIndex,
       "cHcAlarmValueFailedAttempts": cHcAlarmValueFailedAttempts,
       "cHcAlarmOwner": cHcAlarmOwner,
       "cHcAlarmStorageType": cHcAlarmStorageType,
       "cHcAlarmStatus": cHcAlarmStatus,
       "cHcAlarmCapabilitiesObjects": cHcAlarmCapabilitiesObjects,
       "cHcAlarmCapabilities": cHcAlarmCapabilities,
       "cHcAlarmNotifications": cHcAlarmNotifications,
       "cHcAlarmNotifPrefix": cHcAlarmNotifPrefix,
       "cHcRisingAlarm": cHcRisingAlarm,
       "cHcFallingAlarm": cHcFallingAlarm,
       "cHcAlarmConformance": cHcAlarmConformance,
       "cHcAlarmCompliances": cHcAlarmCompliances,
       "cHcAlarmCompliance": cHcAlarmCompliance,
       "cHcAlarmGroups": cHcAlarmGroups,
       "cHcAlarmControlGroup": cHcAlarmControlGroup,
       "cHcAlarmCapabilitiesGroup": cHcAlarmCapabilitiesGroup,
       "cHcAlarmNotificationsGroup": cHcAlarmNotificationsGroup}
)
