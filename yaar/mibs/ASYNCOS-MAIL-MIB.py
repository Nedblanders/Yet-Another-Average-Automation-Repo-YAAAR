# SNMP MIB module (ASYNCOS-MAIL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ASYNCOS-MAIL-MIB.txt
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:22 2026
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

(asyncOSMail,) = mibBuilder.importSymbols(
    "IRONPORT-SMI",
    "asyncOSMail")

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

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

asyncOSMailObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1)
)
if mibBuilder.loadTexts:
    asyncOSMailObjects.setRevisions(
        ("2011-03-07 00:00",
         "2010-07-01 00:00",
         "2009-04-07 00:00",
         "2009-01-15 00:00",
         "2005-03-07 00:00",
         "2005-01-09 00:00")
    )
if mibBuilder.loadTexts:
    asyncOSMailObjects.setLastUpdated("201103070000Z")
if mibBuilder.loadTexts:
    asyncOSMailObjects.setOrganization("IronPort Systems")
if mibBuilder.loadTexts:
    asyncOSMailObjects.setContactInfo(" Cisco IronPort Email and Web Security Customer Service Postal: 950 Elm Avenue San Bruno, CA 94066 USA Tel: +1 (650) 989-6533 E-mail: customercare@ironport.com")
if mibBuilder.loadTexts:
    asyncOSMailObjects.setDescription("MIB for Cisco IronPort Mail Gateway/Email Security Appliances")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs



class _PerCentMemoryUtilization_Type(Integer32):
    """Custom type perCentMemoryUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_PerCentMemoryUtilization_Type.__name__ = "Integer32"
_PerCentMemoryUtilization_Object = MibScalar
perCentMemoryUtilization = _PerCentMemoryUtilization_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 1),
    _PerCentMemoryUtilization_Type()
)
perCentMemoryUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    perCentMemoryUtilization.setStatus("current")
if mibBuilder.loadTexts:
    perCentMemoryUtilization.setDescription("This object provides a general idea of how much memory is being consumed by the appliance software.")


class _PerCentCPUUtilization_Type(Integer32):
    """Custom type perCentCPUUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_PerCentCPUUtilization_Type.__name__ = "Integer32"
_PerCentCPUUtilization_Object = MibScalar
perCentCPUUtilization = _PerCentCPUUtilization_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 2),
    _PerCentCPUUtilization_Type()
)
perCentCPUUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    perCentCPUUtilization.setStatus("current")
if mibBuilder.loadTexts:
    perCentCPUUtilization.setDescription("This object provides a general idea of how busy the CPU is according to the appliance software, within the last 5 seconds of utilization. This measurement may or may not reflect the overall CPU utilization of the appliance, and may or may not be a per-process or a per-thread CPU utilization value.")


class _PerCentDiskIOUtilization_Type(Integer32):
    """Custom type perCentDiskIOUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_PerCentDiskIOUtilization_Type.__name__ = "Integer32"
_PerCentDiskIOUtilization_Object = MibScalar
perCentDiskIOUtilization = _PerCentDiskIOUtilization_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 3),
    _PerCentDiskIOUtilization_Type()
)
perCentDiskIOUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    perCentDiskIOUtilization.setStatus("current")
if mibBuilder.loadTexts:
    perCentDiskIOUtilization.setDescription("This object provides a general idea of how much disk I/O has been generated within the last 5-15 seconds.")


class _PerCentQueueUtilization_Type(Integer32):
    """Custom type perCentQueueUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_PerCentQueueUtilization_Type.__name__ = "Integer32"
_PerCentQueueUtilization_Object = MibScalar
perCentQueueUtilization = _PerCentQueueUtilization_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 4),
    _PerCentQueueUtilization_Type()
)
perCentQueueUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    perCentQueueUtilization.setStatus("current")
if mibBuilder.loadTexts:
    perCentQueueUtilization.setDescription("Percent of total queue capacity used.")


class _QueueAvailabilityStatus_Type(Integer32):
    """Custom type queueAvailabilityStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("queueSpaceAvailable", 1),
          ("queueSpaceShortage", 2),
          ("queueFull", 3))
    )


_QueueAvailabilityStatus_Type.__name__ = "Integer32"
_QueueAvailabilityStatus_Object = MibScalar
queueAvailabilityStatus = _QueueAvailabilityStatus_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 5),
    _QueueAvailabilityStatus_Type()
)
queueAvailabilityStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    queueAvailabilityStatus.setStatus("current")
if mibBuilder.loadTexts:
    queueAvailabilityStatus.setDescription("Queue space status: enough space, queue near full or queue full.")


class _ResourceConservationReason_Type(Integer32):
    """Custom type resourceConservationReason based on Integer32"""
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
        *(("noResourceConservation", 1),
          ("memoryShortage", 2),
          ("queueSpaceShortage", 3),
          ("queueFull", 4))
    )


_ResourceConservationReason_Type.__name__ = "Integer32"
_ResourceConservationReason_Object = MibScalar
resourceConservationReason = _ResourceConservationReason_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 6),
    _ResourceConservationReason_Type()
)
resourceConservationReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    resourceConservationReason.setStatus("current")
if mibBuilder.loadTexts:
    resourceConservationReason.setDescription("Reason system is in Resource Conservation Mode.")


class _MemoryAvailabilityStatus_Type(Integer32):
    """Custom type memoryAvailabilityStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("memoryAvailable", 1),
          ("memoryShortage", 2),
          ("memoryFull", 3))
    )


_MemoryAvailabilityStatus_Type.__name__ = "Integer32"
_MemoryAvailabilityStatus_Object = MibScalar
memoryAvailabilityStatus = _MemoryAvailabilityStatus_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 7),
    _MemoryAvailabilityStatus_Type()
)
memoryAvailabilityStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    memoryAvailabilityStatus.setStatus("current")
if mibBuilder.loadTexts:
    memoryAvailabilityStatus.setDescription("Mail Transfer process's memory availability status.")
_PowerSupplyTable_Object = MibTable
powerSupplyTable = _PowerSupplyTable_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 8)
)
if mibBuilder.loadTexts:
    powerSupplyTable.setStatus("current")
if mibBuilder.loadTexts:
    powerSupplyTable.setDescription("A table of one or power supply entries.")
_PowerSupplyEntry_Object = MibTableRow
powerSupplyEntry = _PowerSupplyEntry_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 8, 1)
)
powerSupplyEntry.setIndexNames(
    (0, "ASYNCOS-MAIL-MIB", "powerSupplyIndex"),
)
if mibBuilder.loadTexts:
    powerSupplyEntry.setStatus("current")
if mibBuilder.loadTexts:
    powerSupplyEntry.setDescription("Entry containing the status of a power supply and the corresponding power supply configuration redundancy state.")


class _PowerSupplyIndex_Type(Integer32):
    """Custom type powerSupplyIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_PowerSupplyIndex_Type.__name__ = "Integer32"
_PowerSupplyIndex_Object = MibTableColumn
powerSupplyIndex = _PowerSupplyIndex_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 8, 1, 1),
    _PowerSupplyIndex_Type()
)
powerSupplyIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    powerSupplyIndex.setStatus("current")
if mibBuilder.loadTexts:
    powerSupplyIndex.setDescription("Unique index for a power supply source. This index is for SNMP purposes only; it has no intrinsic value.")


class _PowerSupplyStatus_Type(Integer32):
    """Custom type powerSupplyStatus based on Integer32"""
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
        *(("powerSupplyNotInstalled", 1),
          ("powerSupplyHealthy", 2),
          ("powerSupplyNoAC", 3),
          ("powerSupplyFaulty", 4))
    )


_PowerSupplyStatus_Type.__name__ = "Integer32"
_PowerSupplyStatus_Object = MibTableColumn
powerSupplyStatus = _PowerSupplyStatus_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 8, 1, 2),
    _PowerSupplyStatus_Type()
)
powerSupplyStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    powerSupplyStatus.setStatus("current")
if mibBuilder.loadTexts:
    powerSupplyStatus.setDescription("Represents the status of a power supply. powerSupplyNotInstalled - The power supply is not detected by the chassis as being physically present. powerSupplyHealthy - The power supply is physically present and is actively servicing the appliance with power. powerSupplyNoAC - The power supply is physically present but is not actively servicing the appliance with power. powerSupplyFaulty - The power supply is failed per the vendor defined operating specifications for the power supply. ")


class _PowerSupplyRedundancy_Type(Integer32):
    """Custom type powerSupplyRedundancy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("powerSupplyRedundancyOK", 1),
          ("powerSupplyRedundancyLost", 2))
    )


_PowerSupplyRedundancy_Type.__name__ = "Integer32"
_PowerSupplyRedundancy_Object = MibTableColumn
powerSupplyRedundancy = _PowerSupplyRedundancy_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 8, 1, 3),
    _PowerSupplyRedundancy_Type()
)
powerSupplyRedundancy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    powerSupplyRedundancy.setStatus("current")
if mibBuilder.loadTexts:
    powerSupplyRedundancy.setDescription("Represents the status of a collection of one or more power supplies. powerSupplyRedundancyOK - All power supplies are in a powerSupplyHealthy state. powerSupplyRedundancyLost - One or more power supplies are in a powerSupplyNotInstalled, powerSupplyNoAC, or powerSupplyFaulty state. ")
_PowerSupplyName_Type = DisplayString
_PowerSupplyName_Object = MibTableColumn
powerSupplyName = _PowerSupplyName_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 8, 1, 4),
    _PowerSupplyName_Type()
)
powerSupplyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    powerSupplyName.setStatus("current")
if mibBuilder.loadTexts:
    powerSupplyName.setDescription("A textual name for a power supply.")
_TemperatureTable_Object = MibTable
temperatureTable = _TemperatureTable_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 9)
)
if mibBuilder.loadTexts:
    temperatureTable.setStatus("current")
if mibBuilder.loadTexts:
    temperatureTable.setDescription("A table of chassis temperature sensor states.")
_TemperatureEntry_Object = MibTableRow
temperatureEntry = _TemperatureEntry_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 9, 1)
)
temperatureEntry.setIndexNames(
    (0, "ASYNCOS-MAIL-MIB", "temperatureIndex"),
)
if mibBuilder.loadTexts:
    temperatureEntry.setStatus("current")
if mibBuilder.loadTexts:
    temperatureEntry.setDescription("An entry in the temperature sensor table representing the status of the corresponding sensor in or on the appliance.")


class _TemperatureIndex_Type(Integer32):
    """Custom type temperatureIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_TemperatureIndex_Type.__name__ = "Integer32"
_TemperatureIndex_Object = MibTableColumn
temperatureIndex = _TemperatureIndex_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 9, 1, 1),
    _TemperatureIndex_Type()
)
temperatureIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    temperatureIndex.setStatus("current")
if mibBuilder.loadTexts:
    temperatureIndex.setDescription("Unique index for the temperature sensor being instrumented. This index is for SNMP purposes only; it has no intrinsic value.")
_DegreesCelsius_Type = Integer32
_DegreesCelsius_Object = MibTableColumn
degreesCelsius = _DegreesCelsius_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 9, 1, 2),
    _DegreesCelsius_Type()
)
degreesCelsius.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    degreesCelsius.setStatus("current")
if mibBuilder.loadTexts:
    degreesCelsius.setDescription("Temperature reading for the sensor being instrumented in Centrigrade units. This is correct according to the relative accuracy of the sensor being instrumented.")
_TemperatureName_Type = DisplayString
_TemperatureName_Object = MibTableColumn
temperatureName = _TemperatureName_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 9, 1, 3),
    _TemperatureName_Type()
)
temperatureName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    temperatureName.setStatus("current")
if mibBuilder.loadTexts:
    temperatureName.setDescription("Textual description for sensor being instrumented. This description is a short textual label, suitable as a human-sensible identification for the rest of the information in the entry.")
_FanTable_Object = MibTable
fanTable = _FanTable_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 10)
)
if mibBuilder.loadTexts:
    fanTable.setStatus("current")
if mibBuilder.loadTexts:
    fanTable.setDescription("A table of chassis fan entries.")
_FanEntry_Object = MibTableRow
fanEntry = _FanEntry_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 10, 1)
)
fanEntry.setIndexNames(
    (0, "ASYNCOS-MAIL-MIB", "fanIndex"),
)
if mibBuilder.loadTexts:
    fanEntry.setStatus("current")
if mibBuilder.loadTexts:
    fanEntry.setDescription("An entry in the chassis fan table with the speed of a fan in the chassis, as well as the name of the corresponding fan.")


class _FanIndex_Type(Integer32):
    """Custom type fanIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_FanIndex_Type.__name__ = "Integer32"
_FanIndex_Object = MibTableColumn
fanIndex = _FanIndex_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 10, 1, 1),
    _FanIndex_Type()
)
fanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    fanIndex.setStatus("current")
if mibBuilder.loadTexts:
    fanIndex.setDescription("Unique index of the chassis fan being instrumented. This index is for SNMP purposes only; it has no intrinsic value.")
_FanRPMs_Type = Gauge32
_FanRPMs_Object = MibTableColumn
fanRPMs = _FanRPMs_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 10, 1, 2),
    _FanRPMs_Type()
)
fanRPMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fanRPMs.setStatus("current")
if mibBuilder.loadTexts:
    fanRPMs.setDescription("Speed in RPMs of a chassis fan being instrumented. The speed that corresponds to a fan failure varies depending on the vendor specification and airflow requirements for the appliance it's instrumented in, but in general when fanRPMs reports 0 RPMs the respective fan has failed.")
_FanName_Type = DisplayString
_FanName_Object = MibTableColumn
fanName = _FanName_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 10, 1, 3),
    _FanName_Type()
)
fanName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    fanName.setStatus("current")
if mibBuilder.loadTexts:
    fanName.setDescription("A textual name of the chassis fan being instrumented.")
_WorkQueueMessages_Type = Gauge32
_WorkQueueMessages_Object = MibScalar
workQueueMessages = _WorkQueueMessages_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 11),
    _WorkQueueMessages_Type()
)
workQueueMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    workQueueMessages.setStatus("current")
if mibBuilder.loadTexts:
    workQueueMessages.setDescription("Number of messages in the work queue.")
_KeyExpirationTable_Object = MibTable
keyExpirationTable = _KeyExpirationTable_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 12)
)
if mibBuilder.loadTexts:
    keyExpirationTable.setStatus("current")
if mibBuilder.loadTexts:
    keyExpirationTable.setDescription("A table of Feature Key expiration entries.")
_KeyExpirationEntry_Object = MibTableRow
keyExpirationEntry = _KeyExpirationEntry_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 12, 1)
)
keyExpirationEntry.setIndexNames(
    (0, "ASYNCOS-MAIL-MIB", "keyExpirationIndex"),
)
if mibBuilder.loadTexts:
    keyExpirationEntry.setStatus("current")
if mibBuilder.loadTexts:
    keyExpirationEntry.setDescription("Entry containing a Feature Key, its expiration status, and whether or not the Feature Key is perpetual.")


class _KeyExpirationIndex_Type(Integer32):
    """Custom type keyExpirationIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_KeyExpirationIndex_Type.__name__ = "Integer32"
_KeyExpirationIndex_Object = MibTableColumn
keyExpirationIndex = _KeyExpirationIndex_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 12, 1, 1),
    _KeyExpirationIndex_Type()
)
keyExpirationIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    keyExpirationIndex.setStatus("current")
if mibBuilder.loadTexts:
    keyExpirationIndex.setDescription("Unique index for a Feature Key applicable to the appliance. This index is for SNMP purposes only; it has no intrinsic value.")
_KeyDescription_Type = DisplayString
_KeyDescription_Object = MibTableColumn
keyDescription = _KeyDescription_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 12, 1, 2),
    _KeyDescription_Type()
)
keyDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    keyDescription.setStatus("current")
if mibBuilder.loadTexts:
    keyDescription.setDescription("Textual description for a Feature Key applicable to the appliance.")
_KeyIsPerpetual_Type = TruthValue
_KeyIsPerpetual_Object = MibTableColumn
keyIsPerpetual = _KeyIsPerpetual_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 12, 1, 3),
    _KeyIsPerpetual_Type()
)
keyIsPerpetual.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    keyIsPerpetual.setStatus("current")
if mibBuilder.loadTexts:
    keyIsPerpetual.setDescription("Boolean value represented by True if Feature Key is perpetual, or False if the Feature Key is normal or expired.")
_KeySecondsUntilExpire_Type = Gauge32
_KeySecondsUntilExpire_Object = MibTableColumn
keySecondsUntilExpire = _KeySecondsUntilExpire_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 12, 1, 4),
    _KeySecondsUntilExpire_Type()
)
keySecondsUntilExpire.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    keySecondsUntilExpire.setStatus("current")
if mibBuilder.loadTexts:
    keySecondsUntilExpire.setDescription("Seconds until the valid Feature Key expires. Only applies to non-perpetual Feature Keys, and is 0 when the Feature Key has expired.")
_UpdateTable_Object = MibTable
updateTable = _UpdateTable_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 13)
)
if mibBuilder.loadTexts:
    updateTable.setStatus("current")
if mibBuilder.loadTexts:
    updateTable.setDescription("A table of one or more update entries.")
_UpdateEntry_Object = MibTableRow
updateEntry = _UpdateEntry_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 13, 1)
)
updateEntry.setIndexNames(
    (0, "ASYNCOS-MAIL-MIB", "updateIndex"),
)
if mibBuilder.loadTexts:
    updateEntry.setStatus("current")
if mibBuilder.loadTexts:
    updateEntry.setDescription("Entry containing a name and number of successful and failed updates for a service, including but not limited to: spam or virus definitions and timezone updates.")


class _UpdateIndex_Type(Integer32):
    """Custom type updateIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_UpdateIndex_Type.__name__ = "Integer32"
_UpdateIndex_Object = MibTableColumn
updateIndex = _UpdateIndex_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 13, 1, 1),
    _UpdateIndex_Type()
)
updateIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    updateIndex.setStatus("current")
if mibBuilder.loadTexts:
    updateIndex.setDescription("Unique index for an update service. This index is for SNMP purposes only; it has no intrinsic value.")
_UpdateServiceName_Type = DisplayString
_UpdateServiceName_Object = MibTableColumn
updateServiceName = _UpdateServiceName_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 13, 1, 2),
    _UpdateServiceName_Type()
)
updateServiceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    updateServiceName.setStatus("current")
if mibBuilder.loadTexts:
    updateServiceName.setDescription("A textual name for an update entry.")
_Updates_Type = Counter32
_Updates_Object = MibTableColumn
updates = _Updates_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 13, 1, 3),
    _Updates_Type()
)
updates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    updates.setStatus("current")
if mibBuilder.loadTexts:
    updates.setDescription("The number of successful attempts that have occurred when updating a service.")
_UpdateFailures_Type = Counter32
_UpdateFailures_Object = MibTableColumn
updateFailures = _UpdateFailures_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 13, 1, 4),
    _UpdateFailures_Type()
)
updateFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    updateFailures.setStatus("current")
if mibBuilder.loadTexts:
    updateFailures.setDescription("The number of failed attempts that have occurred when updating a service.")
_OldestMessageAge_Type = Gauge32
_OldestMessageAge_Object = MibScalar
oldestMessageAge = _OldestMessageAge_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 14),
    _OldestMessageAge_Type()
)
oldestMessageAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oldestMessageAge.setStatus("current")
if mibBuilder.loadTexts:
    oldestMessageAge.setDescription("The number of seconds the oldest message has been in queue")
_OutstandingDNSRequests_Type = Gauge32
_OutstandingDNSRequests_Object = MibScalar
outstandingDNSRequests = _OutstandingDNSRequests_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 15),
    _OutstandingDNSRequests_Type()
)
outstandingDNSRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    outstandingDNSRequests.setStatus("current")
if mibBuilder.loadTexts:
    outstandingDNSRequests.setDescription("Number of DNS requests that have been sent but for which no reply has been received.")
_PendingDNSRequests_Type = Gauge32
_PendingDNSRequests_Object = MibScalar
pendingDNSRequests = _PendingDNSRequests_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 16),
    _PendingDNSRequests_Type()
)
pendingDNSRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pendingDNSRequests.setStatus("current")
if mibBuilder.loadTexts:
    pendingDNSRequests.setDescription("Number of DNS requests waiting to be sent.")
_RaidEvents_Type = Counter32
_RaidEvents_Object = MibScalar
raidEvents = _RaidEvents_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 17),
    _RaidEvents_Type()
)
raidEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    raidEvents.setStatus("current")
if mibBuilder.loadTexts:
    raidEvents.setDescription("The total number of RAID events that have occurred since the last appliance power on event.")
_RaidTable_Object = MibTable
raidTable = _RaidTable_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 18)
)
if mibBuilder.loadTexts:
    raidTable.setStatus("current")
if mibBuilder.loadTexts:
    raidTable.setDescription("Unique index for a drive being instrumented in the appliance. This index is for SNMP purposes only; it has no intrinsic value.")
_RaidEntry_Object = MibTableRow
raidEntry = _RaidEntry_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 18, 1)
)
raidEntry.setIndexNames(
    (0, "ASYNCOS-MAIL-MIB", "raidIndex"),
)
if mibBuilder.loadTexts:
    raidEntry.setStatus("current")
if mibBuilder.loadTexts:
    raidEntry.setDescription("An entry in the RAID table representing the status of a drive attached to a RAID controller in the appliance.")


class _RaidIndex_Type(Integer32):
    """Custom type raidIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_RaidIndex_Type.__name__ = "Integer32"
_RaidIndex_Object = MibTableColumn
raidIndex = _RaidIndex_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 18, 1, 1),
    _RaidIndex_Type()
)
raidIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    raidIndex.setStatus("current")
if mibBuilder.loadTexts:
    raidIndex.setDescription("Unique index for a drive attached to a RAID controller in the appliance. This index is for SNMP purposes only; it has no intrinsic value.")


class _RaidStatus_Type(Integer32):
    """Custom type raidStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("driveHealthy", 1),
          ("driveFailure", 2),
          ("driveRebuild", 3))
    )


_RaidStatus_Type.__name__ = "Integer32"
_RaidStatus_Object = MibTableColumn
raidStatus = _RaidStatus_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 18, 1, 2),
    _RaidStatus_Type()
)
raidStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    raidStatus.setStatus("current")
if mibBuilder.loadTexts:
    raidStatus.setDescription("Represents the status of a a drive attached to a RAID controller in the appliance. driveHealthy - The corresponding drive is connected to the RAID controller and functioning as a healthy member in the RAID volume. driveFailure - The drive is either disconnected from the RAID controller, or has failed to operate within thresholds defined in vendor specifications for the drive and the controller. driveRebuild - The corresponding drive is connected to the RAID controller. It is being rebuilt according to the RAID controller specific rebuild algorithm for the current operating mode of the RAID volume. ")
_RaidID_Type = DisplayString
_RaidID_Object = MibTableColumn
raidID = _RaidID_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 18, 1, 3),
    _RaidID_Type()
)
raidID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    raidID.setStatus("current")
if mibBuilder.loadTexts:
    raidID.setDescription("A textual name for a drive attached to a RAID controller in the appliance.")
_RaidLastError_Type = DisplayString
_RaidLastError_Object = MibTableColumn
raidLastError = _RaidLastError_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 18, 1, 4),
    _RaidLastError_Type()
)
raidLastError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    raidLastError.setStatus("current")
if mibBuilder.loadTexts:
    raidLastError.setDescription("The textual description of the last error message reported by the RAID controller or corresponding driver if one has occurred. This is 'No Error' if the corresponding drive's state is driveHealthy, or a controller or driver defined specific textual description if the drive's state is not driveHealthy.")
_OpenFilesOrSockets_Type = Gauge32
_OpenFilesOrSockets_Object = MibScalar
openFilesOrSockets = _OpenFilesOrSockets_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 19),
    _OpenFilesOrSockets_Type()
)
openFilesOrSockets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    openFilesOrSockets.setStatus("current")
if mibBuilder.loadTexts:
    openFilesOrSockets.setDescription("This object notes how many files or sockets are open on the appliance. In normal operating conditions, the measurement is taken at least once every 5-15 seconds.")
_MailTransferThreads_Type = Gauge32
_MailTransferThreads_Object = MibScalar
mailTransferThreads = _MailTransferThreads_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 20),
    _MailTransferThreads_Type()
)
mailTransferThreads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mailTransferThreads.setStatus("current")
if mibBuilder.loadTexts:
    mailTransferThreads.setDescription("Number of threads that perform some task related to transferring mail.")
_ConnectionURL_Type = DisplayString
_ConnectionURL_Object = MibScalar
connectionURL = _ConnectionURL_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 21),
    _ConnectionURL_Type()
)
connectionURL.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    connectionURL.setStatus("current")
if mibBuilder.loadTexts:
    connectionURL.setDescription("The URL which will be used to test HTTP URL connectivity.")
_HsmErrorReason_Type = DisplayString
_HsmErrorReason_Object = MibScalar
hsmErrorReason = _HsmErrorReason_Object(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 1, 22),
    _HsmErrorReason_Type()
)
hsmErrorReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hsmErrorReason.setStatus("current")
if mibBuilder.loadTexts:
    hsmErrorReason.setDescription("A textual reason describing the last HSM authentication error.")
_AsyncOSMailNotifications_ObjectIdentity = ObjectIdentity
asyncOSMailNotifications = _AsyncOSMailNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2)
)

# Managed Objects groups


# Notification objects

resourceConservationMode = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 1)
)
resourceConservationMode.setObjects(
    ("ASYNCOS-MAIL-MIB", "resourceConservationReason")
)
if mibBuilder.loadTexts:
    resourceConservationMode.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    resourceConservationMode.setDescription("Memory or queue utilization caused system to enter resource conservation mode.")

powerSupplyStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 2)
)
powerSupplyStatusChange.setObjects(
    ("ASYNCOS-MAIL-MIB", "powerSupplyStatus")
)
if mibBuilder.loadTexts:
    powerSupplyStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    powerSupplyStatusChange.setDescription("A powerSupplyStatusChange notification is sent when power supply with powerSupplyName changes states, as per one of the states available in powerSupplyStatus. This notification contains the opaque type for powerSupplyName of the power supply which has changed state.")

highTemperature = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 3)
)
highTemperature.setObjects(
    ("ASYNCOS-MAIL-MIB", "temperatureName")
)
if mibBuilder.loadTexts:
    highTemperature.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    highTemperature.setDescription("A highTemperature notification is sent when the temperature of an instrumented sensor in the chassis has exceeded vendor defined specifications. This notification contains the opaque type for the temperatureName of the sensor which has failed.")

fanFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 4)
)
fanFailure.setObjects(
    ("ASYNCOS-MAIL-MIB", "fanName")
)
if mibBuilder.loadTexts:
    fanFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    fanFailure.setDescription("A fanFailure notification is sent when the speed of the fan is not operating per the vendor defined specifications, as discussed in fanRPMs. This notification contains the opaque type for the fanName of the fan which has failed.")

keyExpiration = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 5)
)
keyExpiration.setObjects(
    ("ASYNCOS-MAIL-MIB", "keyDescription")
)
if mibBuilder.loadTexts:
    keyExpiration.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    keyExpiration.setDescription("A keyExpiration notification is sent when the corresponding Feature Key is pending expiration or has expired. This notification contains the opaque type for the keyDescription of the Feature Key that is pending expiration or has expired.")

updateFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 6)
)
updateFailure.setObjects(
    ("ASYNCOS-MAIL-MIB", "updateServiceName")
)
if mibBuilder.loadTexts:
    updateFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    updateFailure.setDescription("An updateFailure notification is sent when a service fails to update properly. This notification contains the opaque type for the updateServiceName of the update service that has failed.")

raidStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 7)
)
raidStatusChange.setObjects(
    ("ASYNCOS-MAIL-MIB", "raidID")
)
if mibBuilder.loadTexts:
    raidStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    raidStatusChange.setDescription("A raidStatusChange notification is sent when drive with raidID changes states, as per one of the states available in raidStatus. This notification contains the opaque type for raidID of the drive which has changed state.")

connectivityFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 8)
)
connectivityFailure.setObjects(
    ("ASYNCOS-MAIL-MIB", "connectionURL")
)
if mibBuilder.loadTexts:
    connectivityFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    connectivityFailure.setDescription("A connectivityFailure notification is sent when the URL denoted by configured connectionURL is unreachable, or the request returned an HTTP code was not between 200, inclusive, and 300, exclusive. The connectionURL configured is returned when the notification is triggered.")

memoryUtilizationExceeded = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 9)
)
memoryUtilizationExceeded.setObjects(
    ("ASYNCOS-MAIL-MIB", "perCentMemoryUtilization")
)
if mibBuilder.loadTexts:
    memoryUtilizationExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    memoryUtilizationExceeded.setDescription("A memoryUtilizationExceeded notification is sent when the value in perCentMemoryUtilization has exceeded the configured memory usage threshold. The percentage that exceeded the threshold in perCentMemoryUtilization is returned via the notification.")

cpuUtilizationExceeded = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 10)
)
cpuUtilizationExceeded.setObjects(
    ("ASYNCOS-MAIL-MIB", "perCentCPUUtilization")
)
if mibBuilder.loadTexts:
    cpuUtilizationExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpuUtilizationExceeded.setDescription("A cpuUtilizationExceeded notification is sent when the value in perCentCPUUtilization has exceeded the configured CPU usage threshold. The percentage that exceeded the threshold in perCentCPUUtilization is returned via the notification.")

hsmInitializationFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 11)
)
hsmInitializationFailure.setObjects(
    ("ASYNCOS-MAIL-MIB", "hsmErrorReason")
)
if mibBuilder.loadTexts:
    hsmInitializationFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hsmInitializationFailure.setDescription("A hsmInitializationFailure notification is sent when the Hardware Security Module card cannot be initialized. The initialization error in hsmErrorReason is returned via the notification.")

hsmResetLoginFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1, 2, 12)
)
hsmResetLoginFailure.setObjects(
    ("ASYNCOS-MAIL-MIB", "hsmErrorReason")
)
if mibBuilder.loadTexts:
    hsmResetLoginFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hsmResetLoginFailure.setDescription("A hsmResetLoginFailure notification is sent when the Hardware Security Module card is reset due to multiple Crypto Officer login failures. The reset login error in hsmErrorReason is returned via the notification.")


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ASYNCOS-MAIL-MIB",
    **{"asyncOSMailObjects": asyncOSMailObjects,
       "perCentMemoryUtilization": perCentMemoryUtilization,
       "perCentCPUUtilization": perCentCPUUtilization,
       "perCentDiskIOUtilization": perCentDiskIOUtilization,
       "perCentQueueUtilization": perCentQueueUtilization,
       "queueAvailabilityStatus": queueAvailabilityStatus,
       "resourceConservationReason": resourceConservationReason,
       "memoryAvailabilityStatus": memoryAvailabilityStatus,
       "powerSupplyTable": powerSupplyTable,
       "powerSupplyEntry": powerSupplyEntry,
       "powerSupplyIndex": powerSupplyIndex,
       "powerSupplyStatus": powerSupplyStatus,
       "powerSupplyRedundancy": powerSupplyRedundancy,
       "powerSupplyName": powerSupplyName,
       "temperatureTable": temperatureTable,
       "temperatureEntry": temperatureEntry,
       "temperatureIndex": temperatureIndex,
       "degreesCelsius": degreesCelsius,
       "temperatureName": temperatureName,
       "fanTable": fanTable,
       "fanEntry": fanEntry,
       "fanIndex": fanIndex,
       "fanRPMs": fanRPMs,
       "fanName": fanName,
       "workQueueMessages": workQueueMessages,
       "keyExpirationTable": keyExpirationTable,
       "keyExpirationEntry": keyExpirationEntry,
       "keyExpirationIndex": keyExpirationIndex,
       "keyDescription": keyDescription,
       "keyIsPerpetual": keyIsPerpetual,
       "keySecondsUntilExpire": keySecondsUntilExpire,
       "updateTable": updateTable,
       "updateEntry": updateEntry,
       "updateIndex": updateIndex,
       "updateServiceName": updateServiceName,
       "updates": updates,
       "updateFailures": updateFailures,
       "oldestMessageAge": oldestMessageAge,
       "outstandingDNSRequests": outstandingDNSRequests,
       "pendingDNSRequests": pendingDNSRequests,
       "raidEvents": raidEvents,
       "raidTable": raidTable,
       "raidEntry": raidEntry,
       "raidIndex": raidIndex,
       "raidStatus": raidStatus,
       "raidID": raidID,
       "raidLastError": raidLastError,
       "openFilesOrSockets": openFilesOrSockets,
       "mailTransferThreads": mailTransferThreads,
       "connectionURL": connectionURL,
       "hsmErrorReason": hsmErrorReason,
       "asyncOSMailNotifications": asyncOSMailNotifications,
       "resourceConservationMode": resourceConservationMode,
       "powerSupplyStatusChange": powerSupplyStatusChange,
       "highTemperature": highTemperature,
       "fanFailure": fanFailure,
       "keyExpiration": keyExpiration,
       "updateFailure": updateFailure,
       "raidStatusChange": raidStatusChange,
       "connectivityFailure": connectivityFailure,
       "memoryUtilizationExceeded": memoryUtilizationExceeded,
       "cpuUtilizationExceeded": cpuUtilizationExceeded,
       "hsmInitializationFailure": hsmInitializationFailure,
       "hsmResetLoginFailure": hsmResetLoginFailure}
)
