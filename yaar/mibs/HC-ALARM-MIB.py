# SNMP MIB module (HC-ALARM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\HC-ALARM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:30:12 2026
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

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(OwnerString,
 rmon,
 rmonEventGroup) = mibBuilder.importSymbols(
    "RMON-MIB",
    "OwnerString",
    "rmon",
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

hcAlarmMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 16, 29)
)
if mibBuilder.loadTexts:
    hcAlarmMIB.setRevisions(
        ("2002-12-16 00:00",)
    )
if mibBuilder.loadTexts:
    hcAlarmMIB.setLastUpdated("200212160000Z")
if mibBuilder.loadTexts:
    hcAlarmMIB.setOrganization("IETF RMONMIB Working Group")
if mibBuilder.loadTexts:
    hcAlarmMIB.setContactInfo(" Andy Bierman Cisco Systems, Inc. Tel: +1 408 527-3711 E-mail: abierman@cisco.com Postal: 170 West Tasman Drive San Jose, CA USA 95134 Keith McCloghrie Cisco Systems, Inc. Tel: +1 408 526-5260 E-mail: kzm@cisco.com Postal: 170 West Tasman Drive San Jose, CA USA 95134 Send comments to <rmonmib@ietf.org> Mailing list subscription info: http://www.ietf.org/mailman/listinfo/rmonmib ")
if mibBuilder.loadTexts:
    hcAlarmMIB.setDescription("This module defines Remote Monitoring MIB extensions for High Capacity Alarms. Copyright (C) The Internet Society (2002). This version of this MIB module is part of RFC 3434; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class HcValueStatus(TextualConvention, Integer32):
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
        description = "This data type indicates the validity and sign of the data in associated object instances which represent the absolute value of a high capacity numeric quantity. Such an object may be represented with one or more object instances. An object of type HcValueStatus MUST be defined within the same structure as the object(s) representing the high capacity absolute value. If the associated object instance(s) representing the high capacity absolute value could not be accessed during the sampling interval, and is therefore invalid, then the associated HcValueStatus object will contain the value 'valueNotAvailable(1)'. If the associated object instance(s) representing the high capacity absolute value are valid and actual value of the sample is greater than or equal to zero, then the associated HcValueStatus object will contain the value 'valuePositive(2)'. If the associated object instance(s) representing the high capacity absolute value are valid and the actual value of the sample is less than zero, then the associated HcValueStatus object will contain the value 'valueNegative(3)'. The associated absolute value should be multiplied by -1 to obtain the true sample value."


# MIB Managed Objects in the order of their OIDs

_HcAlarmObjects_ObjectIdentity = ObjectIdentity
hcAlarmObjects = _HcAlarmObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 29, 1)
)
_HcAlarmControlObjects_ObjectIdentity = ObjectIdentity
hcAlarmControlObjects = _HcAlarmControlObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1)
)
_HcAlarmTable_Object = MibTable
hcAlarmTable = _HcAlarmTable_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1)
)
if mibBuilder.loadTexts:
    hcAlarmTable.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmTable.setDescription("A list of entries for the configuration of high capacity alarms.")
_HcAlarmEntry_Object = MibTableRow
hcAlarmEntry = _HcAlarmEntry_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1)
)
hcAlarmEntry.setIndexNames(
    (0, "HC-ALARM-MIB", "hcAlarmIndex"),
)
if mibBuilder.loadTexts:
    hcAlarmEntry.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmEntry.setDescription("A conceptual row in the hcAlarmTable. Entries are usually created in this table by management application action, but may also be created by agent action as well.")


class _HcAlarmIndex_Type(Integer32):
    """Custom type hcAlarmIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_HcAlarmIndex_Type.__name__ = "Integer32"
_HcAlarmIndex_Object = MibTableColumn
hcAlarmIndex = _HcAlarmIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 1),
    _HcAlarmIndex_Type()
)
hcAlarmIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    hcAlarmIndex.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmIndex.setDescription("An arbitrary integer index value used to uniquely identify this high capacity alarm entry.")


class _HcAlarmInterval_Type(Integer32):
    """Custom type hcAlarmInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_HcAlarmInterval_Type.__name__ = "Integer32"
_HcAlarmInterval_Object = MibTableColumn
hcAlarmInterval = _HcAlarmInterval_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 2),
    _HcAlarmInterval_Type()
)
hcAlarmInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmInterval.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    hcAlarmInterval.setDescription("The interval in seconds over which the data is sampled and compared with the rising and falling thresholds. When setting this variable, care should be taken in the case of deltaValue sampling - the interval should be set short enough that the sampled variable is very unlikely to increase or decrease by more than 2^63 - 1 during a single sampling interval. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")
_HcAlarmVariable_Type = VariablePointer
_HcAlarmVariable_Object = MibTableColumn
hcAlarmVariable = _HcAlarmVariable_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 3),
    _HcAlarmVariable_Type()
)
hcAlarmVariable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmVariable.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmVariable.setDescription("The object identifier of the particular variable to be sampled. Only variables that resolve to an ASN.1 primitive type of INTEGER (INTEGER, Integer32, Counter32, Counter64, Gauge, or TimeTicks) may be sampled. Because SNMP access control is articulated entirely in terms of the contents of MIB views, no access control mechanism exists that can restrict the value of this object to identify only those objects that exist in a particular MIB view. Because there is thus no acceptable means of restricting the read access that could be obtained through the alarm mechanism, the probe must only grant write access to this object in those views that have read access to all objects on the probe. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")


class _HcAlarmSampleType_Type(Integer32):
    """Custom type hcAlarmSampleType based on Integer32"""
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


_HcAlarmSampleType_Type.__name__ = "Integer32"
_HcAlarmSampleType_Object = MibTableColumn
hcAlarmSampleType = _HcAlarmSampleType_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 4),
    _HcAlarmSampleType_Type()
)
hcAlarmSampleType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmSampleType.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmSampleType.setDescription("The method of sampling the selected variable and calculating the value to be compared against the thresholds. If the value of this object is absoluteValue(1), the value of the selected variable will be compared directly with the thresholds at the end of the sampling interval. If the value of this object is deltaValue(2), the value of the selected variable at the last sample will be subtracted from the current value, and the difference compared with the thresholds. If the associated hcAlarmVariable instance could not be obtained at the previous sample interval, then a delta sample is not possible, and the value of the associated hcAlarmValueStatus object for this interval will be valueNotAvailable(1). This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")
_HcAlarmAbsValue_Type = CounterBasedGauge64
_HcAlarmAbsValue_Object = MibTableColumn
hcAlarmAbsValue = _HcAlarmAbsValue_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 5),
    _HcAlarmAbsValue_Type()
)
hcAlarmAbsValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hcAlarmAbsValue.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmAbsValue.setDescription("The absolute value (i.e., unsigned value) of the hcAlarmVariable statistic during the last sampling period. The value during the current sampling period is not made available until the period is completed. To obtain the true value for this sampling interval, the associated instance of hcAlarmValueStatus must be checked, and the value of this object adjusted as necessary. If the MIB instance could not be accessed during the sampling interval, then this object will have a value of zero and the associated instance of hcAlarmValueStatus will be set to 'valueNotAvailable(1)'.")
_HcAlarmValueStatus_Type = HcValueStatus
_HcAlarmValueStatus_Object = MibTableColumn
hcAlarmValueStatus = _HcAlarmValueStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 6),
    _HcAlarmValueStatus_Type()
)
hcAlarmValueStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hcAlarmValueStatus.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmValueStatus.setDescription("This object indicates the validity and sign of the data for the hcAlarmAbsValue object, as described in the HcValueStatus textual convention.")


class _HcAlarmStartupAlarm_Type(Integer32):
    """Custom type hcAlarmStartupAlarm based on Integer32"""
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


_HcAlarmStartupAlarm_Type.__name__ = "Integer32"
_HcAlarmStartupAlarm_Object = MibTableColumn
hcAlarmStartupAlarm = _HcAlarmStartupAlarm_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 7),
    _HcAlarmStartupAlarm_Type()
)
hcAlarmStartupAlarm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmStartupAlarm.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmStartupAlarm.setDescription("The alarm that may be sent when this entry is first set to active. If the first sample after this entry becomes active is greater than or equal to the rising threshold and this object is equal to risingAlarm(1) or risingOrFallingAlarm(3), then a single rising alarm will be generated. If the first sample after this entry becomes valid is less than or equal to the falling threshold and this object is equal to fallingAlarm(2) or risingOrFallingAlarm(3), then a single falling alarm will be generated. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")
_HcAlarmRisingThreshAbsValueLo_Type = Unsigned32
_HcAlarmRisingThreshAbsValueLo_Object = MibTableColumn
hcAlarmRisingThreshAbsValueLo = _HcAlarmRisingThreshAbsValueLo_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 8),
    _HcAlarmRisingThreshAbsValueLo_Type()
)
hcAlarmRisingThreshAbsValueLo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmRisingThreshAbsValueLo.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmRisingThreshAbsValueLo.setDescription("The lower 32 bits of the absolute value for threshold for the sampled statistic. The actual threshold value is determined by the associated instances of the hcAlarmRisingThreshAbsValueHi and hcAlarmRisingThresholdValStatus objects, as follows: ABS(threshold) = hcAlarmRisingThreshAbsValueLo + (hcAlarmRisingThreshAbsValueHi * 2^^32) The absolute value of the threshold is adjusted as required, as described in the HcValueStatus textual convention. These three object instances are conceptually combined to represent the rising threshold for this entry. When the current sampled value is greater than or equal to this threshold, and the value at the last sampling interval was less than this threshold, a single event will be generated. A single event will also be generated if the first sample after this entry becomes valid is greater than or equal to this threshold and the associated hcAlarmStartupAlarm is equal to risingAlarm(1) or risingOrFallingAlarm(3). After a rising event is generated, another such event will not be generated until the sampled value falls below this threshold and reaches the threshold identified by the hcAlarmFallingThreshAbsValueLo, hcAlarmFallingThreshAbsValueHi, and hcAlarmFallingThresholdValStatus objects. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")
_HcAlarmRisingThreshAbsValueHi_Type = Unsigned32
_HcAlarmRisingThreshAbsValueHi_Object = MibTableColumn
hcAlarmRisingThreshAbsValueHi = _HcAlarmRisingThreshAbsValueHi_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 9),
    _HcAlarmRisingThreshAbsValueHi_Type()
)
hcAlarmRisingThreshAbsValueHi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmRisingThreshAbsValueHi.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmRisingThreshAbsValueHi.setDescription("The upper 32 bits of the absolute value for threshold for the sampled statistic. The actual threshold value is determined by the associated instances of the hcAlarmRisingThreshAbsValueLo and hcAlarmRisingThresholdValStatus objects, as follows: ABS(threshold) = hcAlarmRisingThreshAbsValueLo + (hcAlarmRisingThreshAbsValueHi * 2^^32) The absolute value of the threshold is adjusted as required, as described in the HcValueStatus textual convention. These three object instances are conceptually combined to represent the rising threshold for this entry. When the current sampled value is greater than or equal to this threshold, and the value at the last sampling interval was less than this threshold, a single event will be generated. A single event will also be generated if the first sample after this entry becomes valid is greater than or equal to this threshold and the associated hcAlarmStartupAlarm is equal to risingAlarm(1) or risingOrFallingAlarm(3). After a rising event is generated, another such event will not be generated until the sampled value falls below this threshold and reaches the threshold identified by the hcAlarmFallingThreshAbsValueLo, hcAlarmFallingThreshAbsValueHi, and hcAlarmFallingThresholdValStatus objects. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")
_HcAlarmRisingThresholdValStatus_Type = HcValueStatus
_HcAlarmRisingThresholdValStatus_Object = MibTableColumn
hcAlarmRisingThresholdValStatus = _HcAlarmRisingThresholdValStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 10),
    _HcAlarmRisingThresholdValStatus_Type()
)
hcAlarmRisingThresholdValStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmRisingThresholdValStatus.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmRisingThresholdValStatus.setDescription("This object indicates the sign of the data for the rising threshold, as defined by the hcAlarmRisingThresAbsValueLo and hcAlarmRisingThresAbsValueHi objects, as described in the HcValueStatus textual convention. The enumeration 'valueNotAvailable(1)' is not allowed, and the associated hcAlarmStatus object cannot be equal to 'active(1)' if this object is set to this value. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")
_HcAlarmFallingThreshAbsValueLo_Type = Unsigned32
_HcAlarmFallingThreshAbsValueLo_Object = MibTableColumn
hcAlarmFallingThreshAbsValueLo = _HcAlarmFallingThreshAbsValueLo_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 11),
    _HcAlarmFallingThreshAbsValueLo_Type()
)
hcAlarmFallingThreshAbsValueLo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmFallingThreshAbsValueLo.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmFallingThreshAbsValueLo.setDescription("The lower 32 bits of the absolute value for threshold for the sampled statistic. The actual threshold value is determined by the associated instances of the hcAlarmFallingThreshAbsValueHi and hcAlarmFallingThresholdValStatus objects, as follows: ABS(threshold) = hcAlarmFallingThreshAbsValueLo + (hcAlarmFallingThreshAbsValueHi * 2^^32) The absolute value of the threshold is adjusted as required, as described in the HcValueStatus textual convention. These three object instances are conceptually combined to represent the falling threshold for this entry. When the current sampled value is less than or equal to this threshold, and the value at the last sampling interval was greater than this threshold, a single event will be generated. A single event will also be generated if the first sample after this entry becomes valid is less than or equal to this threshold and the associated hcAlarmStartupAlarm is equal to fallingAlarm(2) or risingOrFallingAlarm(3). After a falling event is generated, another such event will not be generated until the sampled value rises above this threshold and reaches the threshold identified by the hcAlarmRisingThreshAbsValueLo, hcAlarmRisingThreshAbsValueHi, and hcAlarmRisingThresholdValStatus objects. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")
_HcAlarmFallingThreshAbsValueHi_Type = Unsigned32
_HcAlarmFallingThreshAbsValueHi_Object = MibTableColumn
hcAlarmFallingThreshAbsValueHi = _HcAlarmFallingThreshAbsValueHi_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 12),
    _HcAlarmFallingThreshAbsValueHi_Type()
)
hcAlarmFallingThreshAbsValueHi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmFallingThreshAbsValueHi.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmFallingThreshAbsValueHi.setDescription("The upper 32 bits of the absolute value for threshold for the sampled statistic. The actual threshold value is determined by the associated instances of the hcAlarmFallingThreshAbsValueLo and hcAlarmFallingThresholdValStatus objects, as follows: ABS(threshold) = hcAlarmFallingThreshAbsValueLo + (hcAlarmFallingThreshAbsValueHi * 2^^32) The absolute value of the threshold is adjusted as required, as described in the HcValueStatus textual convention. These three object instances are conceptually combined to represent the falling threshold for this entry. When the current sampled value is less than or equal to this threshold, and the value at the last sampling interval was greater than this threshold, a single event will be generated. A single event will also be generated if the first sample after this entry becomes valid is less than or equal to this threshold and the associated hcAlarmStartupAlarm is equal to fallingAlarm(2) or risingOrFallingAlarm(3). After a falling event is generated, another such event will not be generated until the sampled value rises above this threshold and reaches the threshold identified by the hcAlarmRisingThreshAbsValueLo, hcAlarmRisingThreshAbsValueHi, and hcAlarmRisingThresholdValStatus objects. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")
_HcAlarmFallingThresholdValStatus_Type = HcValueStatus
_HcAlarmFallingThresholdValStatus_Object = MibTableColumn
hcAlarmFallingThresholdValStatus = _HcAlarmFallingThresholdValStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 13),
    _HcAlarmFallingThresholdValStatus_Type()
)
hcAlarmFallingThresholdValStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmFallingThresholdValStatus.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmFallingThresholdValStatus.setDescription("This object indicates the sign of the data for the falling threshold, as defined by the hcAlarmFallingThreshAbsValueLo and hcAlarmFallingThreshAbsValueHi objects, as described in the HcValueStatus textual convention. The enumeration 'valueNotAvailable(1)' is not allowed, and the associated hcAlarmStatus object cannot be equal to 'active(1)' if this object is set to this value. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")


class _HcAlarmRisingEventIndex_Type(Integer32):
    """Custom type hcAlarmRisingEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_HcAlarmRisingEventIndex_Type.__name__ = "Integer32"
_HcAlarmRisingEventIndex_Object = MibTableColumn
hcAlarmRisingEventIndex = _HcAlarmRisingEventIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 14),
    _HcAlarmRisingEventIndex_Type()
)
hcAlarmRisingEventIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmRisingEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmRisingEventIndex.setDescription("The index of the eventEntry that is used when a rising threshold is crossed. The eventEntry identified by a particular value of this index is the same as identified by the same value of the eventIndex object. If there is no corresponding entry in the eventTable, then no association exists. In particular, if this value is zero, no associated event will be generated, as zero is not a valid event index. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")


class _HcAlarmFallingEventIndex_Type(Integer32):
    """Custom type hcAlarmFallingEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_HcAlarmFallingEventIndex_Type.__name__ = "Integer32"
_HcAlarmFallingEventIndex_Object = MibTableColumn
hcAlarmFallingEventIndex = _HcAlarmFallingEventIndex_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 15),
    _HcAlarmFallingEventIndex_Type()
)
hcAlarmFallingEventIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmFallingEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmFallingEventIndex.setDescription("The index of the eventEntry that is used when a falling threshold is crossed. The eventEntry identified by a particular value of this index is the same as identified by the same value of the eventIndex object. If there is no corresponding entry in the eventTable, then no association exists. In particular, if this value is zero, no associated event will be generated, as zero is not a valid event index. This object may not be modified if the associated hcAlarmStatus object is equal to active(1).")
_HcAlarmValueFailedAttempts_Type = Counter32
_HcAlarmValueFailedAttempts_Object = MibTableColumn
hcAlarmValueFailedAttempts = _HcAlarmValueFailedAttempts_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 16),
    _HcAlarmValueFailedAttempts_Type()
)
hcAlarmValueFailedAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hcAlarmValueFailedAttempts.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmValueFailedAttempts.setDescription("The number of times the associated hcAlarmVariable instance was polled on behalf of this hcAlarmEntry, (while in the active state) and the value was not available. This counter may experience a discontinuity if the agent restarts, indicated by the value of sysUpTime.")
_HcAlarmOwner_Type = OwnerString
_HcAlarmOwner_Object = MibTableColumn
hcAlarmOwner = _HcAlarmOwner_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 17),
    _HcAlarmOwner_Type()
)
hcAlarmOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmOwner.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmOwner.setDescription("The entity that configured this entry and is therefore using the resources assigned to it.")
_HcAlarmStorageType_Type = StorageType
_HcAlarmStorageType_Object = MibTableColumn
hcAlarmStorageType = _HcAlarmStorageType_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 18),
    _HcAlarmStorageType_Type()
)
hcAlarmStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmStorageType.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmStorageType.setDescription("The type of non-volatile storage configured for this entry. If this object is equal to 'permanent(4)', then the associated hcAlarmRisingEventIndex and hcAlarmFallingEventIndex objects must be writable.")
_HcAlarmStatus_Type = RowStatus
_HcAlarmStatus_Object = MibTableColumn
hcAlarmStatus = _HcAlarmStatus_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 1, 1, 1, 19),
    _HcAlarmStatus_Type()
)
hcAlarmStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hcAlarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmStatus.setDescription("The status of this row. An entry MUST NOT exist in the active state unless all objects in the entry have an appropriate value, as described in the description clause for each writable object. The hcAlarmStatus object may be modified if the associated instance of this object is equal to active(1), notInService(2), or notReady(3). All other writable objects may be modified if the associated instance of this object is equal to notInService(2) or notReady(3).")
_HcAlarmCapabilitiesObjects_ObjectIdentity = ObjectIdentity
hcAlarmCapabilitiesObjects = _HcAlarmCapabilitiesObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 2)
)


class _HcAlarmCapabilities_Type(Bits):
    """Custom type hcAlarmCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("hcAlarmCreation", 0),
          ("hcAlarmNvStorage", 1))
    )

_HcAlarmCapabilities_Type.__name__ = "Bits"
_HcAlarmCapabilities_Object = MibScalar
hcAlarmCapabilities = _HcAlarmCapabilities_Object(
    (1, 3, 6, 1, 2, 1, 16, 29, 1, 2, 1),
    _HcAlarmCapabilities_Type()
)
hcAlarmCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hcAlarmCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmCapabilities.setDescription("An indication of the high capacity alarm capabilities supported by this agent. If the 'hcAlarmCreation' BIT is set, then this agent allows NMS applications to create entries in the hcAlarmTable. If the 'hcAlarmNvStorage' BIT is set, then this agent allows entries in the hcAlarmTable which will be recreated after a system restart, as controlled by the hcAlarmStorageType object.")
_HcAlarmNotifications_ObjectIdentity = ObjectIdentity
hcAlarmNotifications = _HcAlarmNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 29, 2)
)
_HcAlarmNotifPrefix_ObjectIdentity = ObjectIdentity
hcAlarmNotifPrefix = _HcAlarmNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 29, 2, 0)
)
_HcAlarmConformance_ObjectIdentity = ObjectIdentity
hcAlarmConformance = _HcAlarmConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 29, 3)
)
_HcAlarmCompliances_ObjectIdentity = ObjectIdentity
hcAlarmCompliances = _HcAlarmCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 29, 3, 1)
)
_HcAlarmGroups_ObjectIdentity = ObjectIdentity
hcAlarmGroups = _HcAlarmGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 16, 29, 3, 2)
)

# Managed Objects groups

hcAlarmControlGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 29, 3, 2, 1)
)
hcAlarmControlGroup.setObjects(
      *(("HC-ALARM-MIB", "hcAlarmInterval"),
        ("HC-ALARM-MIB", "hcAlarmVariable"),
        ("HC-ALARM-MIB", "hcAlarmSampleType"),
        ("HC-ALARM-MIB", "hcAlarmAbsValue"),
        ("HC-ALARM-MIB", "hcAlarmValueStatus"),
        ("HC-ALARM-MIB", "hcAlarmStartupAlarm"),
        ("HC-ALARM-MIB", "hcAlarmRisingThreshAbsValueLo"),
        ("HC-ALARM-MIB", "hcAlarmRisingThreshAbsValueHi"),
        ("HC-ALARM-MIB", "hcAlarmRisingThresholdValStatus"),
        ("HC-ALARM-MIB", "hcAlarmFallingThreshAbsValueLo"),
        ("HC-ALARM-MIB", "hcAlarmFallingThreshAbsValueHi"),
        ("HC-ALARM-MIB", "hcAlarmFallingThresholdValStatus"),
        ("HC-ALARM-MIB", "hcAlarmRisingEventIndex"),
        ("HC-ALARM-MIB", "hcAlarmFallingEventIndex"),
        ("HC-ALARM-MIB", "hcAlarmValueFailedAttempts"),
        ("HC-ALARM-MIB", "hcAlarmOwner"),
        ("HC-ALARM-MIB", "hcAlarmStorageType"),
        ("HC-ALARM-MIB", "hcAlarmStatus"))
)
if mibBuilder.loadTexts:
    hcAlarmControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmControlGroup.setDescription("A collection of objects used to configure entries for high capacity alarm threshold monitoring purposes.")

hcAlarmCapabilitiesGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 16, 29, 3, 2, 2)
)
hcAlarmCapabilitiesGroup.setObjects(
    ("HC-ALARM-MIB", "hcAlarmCapabilities")
)
if mibBuilder.loadTexts:
    hcAlarmCapabilitiesGroup.setStatus("current")
if mibBuilder.loadTexts:
    hcAlarmCapabilitiesGroup.setDescription("A collection of objects used to indicate an agent's high capacity alarm threshold monitoring capabilities.")


# Notification objects

hcRisingAlarm = NotificationType(
    (1, 3, 6, 1, 2, 1, 16, 29, 2, 0, 1)
)
hcRisingAlarm.setObjects(
      *(("HC-ALARM-MIB", "hcAlarmVariable"),
        ("HC-ALARM-MIB", "hcAlarmSampleType"),
        ("HC-ALARM-MIB", "hcAlarmAbsValue"),
        ("HC-ALARM-MIB", "hcAlarmValueStatus"),
        ("HC-ALARM-MIB", "hcAlarmRisingThreshAbsValueLo"),
        ("HC-ALARM-MIB", "hcAlarmRisingThreshAbsValueHi"),
        ("HC-ALARM-MIB", "hcAlarmRisingThresholdValStatus"),
        ("HC-ALARM-MIB", "hcAlarmRisingEventIndex"))
)
if mibBuilder.loadTexts:
    hcRisingAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hcRisingAlarm.setDescription("The SNMP notification that is generated when a high capacity alarm entry crosses its rising threshold and generates an event that is configured for sending SNMP traps. The hcAlarmEntry object instances identified in the OBJECTS clause are from the entry that causes this notification to be generated.")

hcFallingAlarm = NotificationType(
    (1, 3, 6, 1, 2, 1, 16, 29, 2, 0, 2)
)
hcFallingAlarm.setObjects(
      *(("HC-ALARM-MIB", "hcAlarmVariable"),
        ("HC-ALARM-MIB", "hcAlarmSampleType"),
        ("HC-ALARM-MIB", "hcAlarmAbsValue"),
        ("HC-ALARM-MIB", "hcAlarmValueStatus"),
        ("HC-ALARM-MIB", "hcAlarmFallingThreshAbsValueLo"),
        ("HC-ALARM-MIB", "hcAlarmFallingThreshAbsValueHi"),
        ("HC-ALARM-MIB", "hcAlarmFallingThresholdValStatus"),
        ("HC-ALARM-MIB", "hcAlarmFallingEventIndex"))
)
if mibBuilder.loadTexts:
    hcFallingAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hcFallingAlarm.setDescription("The SNMP notification that is generated when a high capacity alarm entry crosses its falling threshold and generates an event that is configured for sending SNMP traps. The hcAlarmEntry object instances identified in the OBJECTS clause are from the entry that causes this notification to be generated.")


# Notifications groups

hcAlarmNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 16, 29, 3, 2, 3)
)
hcAlarmNotificationsGroup.setObjects(
      *(("HC-ALARM-MIB", "hcRisingAlarm"),
        ("HC-ALARM-MIB", "hcFallingAlarm"))
)
if mibBuilder.loadTexts:
    hcAlarmNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hcAlarmNotificationsGroup.setDescription("A collection of notifications to deliver information related to a high capacity rising or falling threshold event to a management application.")


# Agent capabilities


# Module compliance

hcAlarmCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 16, 29, 3, 1, 1)
)
hcAlarmCompliance.setObjects(
      *(("HC-ALARM-MIB", "hcAlarmControlGroup"),
        ("HC-ALARM-MIB", "hcAlarmCapabilitiesGroup"),
        ("HC-ALARM-MIB", "hcAlarmNotificationsGroup"),
        ("RMON-MIB", "rmonEventGroup"))
)
if mibBuilder.loadTexts:
    hcAlarmCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hcAlarmCompliance.setDescription("Describes the requirements for conformance to the High Capacity Alarm MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "HC-ALARM-MIB",
    **{"HcValueStatus": HcValueStatus,
       "hcAlarmMIB": hcAlarmMIB,
       "hcAlarmObjects": hcAlarmObjects,
       "hcAlarmControlObjects": hcAlarmControlObjects,
       "hcAlarmTable": hcAlarmTable,
       "hcAlarmEntry": hcAlarmEntry,
       "hcAlarmIndex": hcAlarmIndex,
       "hcAlarmInterval": hcAlarmInterval,
       "hcAlarmVariable": hcAlarmVariable,
       "hcAlarmSampleType": hcAlarmSampleType,
       "hcAlarmAbsValue": hcAlarmAbsValue,
       "hcAlarmValueStatus": hcAlarmValueStatus,
       "hcAlarmStartupAlarm": hcAlarmStartupAlarm,
       "hcAlarmRisingThreshAbsValueLo": hcAlarmRisingThreshAbsValueLo,
       "hcAlarmRisingThreshAbsValueHi": hcAlarmRisingThreshAbsValueHi,
       "hcAlarmRisingThresholdValStatus": hcAlarmRisingThresholdValStatus,
       "hcAlarmFallingThreshAbsValueLo": hcAlarmFallingThreshAbsValueLo,
       "hcAlarmFallingThreshAbsValueHi": hcAlarmFallingThreshAbsValueHi,
       "hcAlarmFallingThresholdValStatus": hcAlarmFallingThresholdValStatus,
       "hcAlarmRisingEventIndex": hcAlarmRisingEventIndex,
       "hcAlarmFallingEventIndex": hcAlarmFallingEventIndex,
       "hcAlarmValueFailedAttempts": hcAlarmValueFailedAttempts,
       "hcAlarmOwner": hcAlarmOwner,
       "hcAlarmStorageType": hcAlarmStorageType,
       "hcAlarmStatus": hcAlarmStatus,
       "hcAlarmCapabilitiesObjects": hcAlarmCapabilitiesObjects,
       "hcAlarmCapabilities": hcAlarmCapabilities,
       "hcAlarmNotifications": hcAlarmNotifications,
       "hcAlarmNotifPrefix": hcAlarmNotifPrefix,
       "hcRisingAlarm": hcRisingAlarm,
       "hcFallingAlarm": hcFallingAlarm,
       "hcAlarmConformance": hcAlarmConformance,
       "hcAlarmCompliances": hcAlarmCompliances,
       "hcAlarmCompliance": hcAlarmCompliance,
       "hcAlarmGroups": hcAlarmGroups,
       "hcAlarmControlGroup": hcAlarmControlGroup,
       "hcAlarmCapabilitiesGroup": hcAlarmCapabilitiesGroup,
       "hcAlarmNotificationsGroup": hcAlarmNotificationsGroup}
)
