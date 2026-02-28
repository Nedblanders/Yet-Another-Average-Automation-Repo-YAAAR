# SNMP MIB module (CISCO-ENTITY-PERFORMANCE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-PERFORMANCE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:29 2026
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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoEntityPerformanceMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 756)
)
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIB.setRevisions(
        ("2014-06-18 00:00",
         "2010-09-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIB.setLastUpdated("201406180000Z")
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIB.setDescription("This MIB module defines managed objects that facilitate to monitor performance of any physical entity, which are listed in the ENTITY-MIB (RFC 4133) entPhysicalTable. The performance monitoring includes utilization, input/output packet/byte rates, etc. This monitoring is through the measurement periods of current, 1-minute, 5-minutes, 15-minutes. The performance data calculation method would vary for each entity for a specific interval, hence users of this MIB should obtain the information using the object cepStatsAlgorithm for a specific interval. The performance statistics can be accumulated for the 1-minute, 5-minutes and 15-minutes (recommended) intervals. At any one time, an agent maintains one current (incomplete) interval for each interval type and up to 96 completed interval number. Fewer than 96 interval number of data will be available if the agent has been restarted within the last 24 hours for 15 minutes interval, 8 hours for 5 minutes interval, and 1.36 hours for 1 minute interval. There is no requirement for an agent to ensure fixed relationship between the start of a one/five/fifteen minute intervals and wall clock, however some agents may align the fifteen minutes interval with quarter hours. The following terminologies apply within the scope of this MIB. o entity - Any physical entity which can support performance monitoring as specified in this MIB o Utilization - The ratio of current usage to the maximum capacity the entity can handle o Input - Communication channel where packets arrive on the entity o Output - Communication channel where packets leave the entity Acronyms ======== SMA - Simple Moving Average")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoEntPerfMeasurement(TextualConvention, Counter64):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This textual convention indicates the measurement of entity performance."


class CiscoEntPerfRange(TextualConvention, Integer32):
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
        *(("rangePercentage", 1),
          ("rangeInt32", 2),
          ("rangeInt64", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates the allowed range for the specified measurement of entity performance. rangePercentage(1) 0 - 100 rangeInt32(2) 0 - 4294967295 rangeInt64(3) 0 - 18446744073709551615"


class CiscoEntPerfType(TextualConvention, Integer32):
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
              7)
        )
    )
    namedValues = NamedValues(
        *(("utilization", 1),
          ("bitInputRate", 2),
          ("bitOutputRate", 3),
          ("bitDropRate", 4),
          ("packetInputRate", 5),
          ("packetOutputRate", 6),
          ("packetDropRate", 7))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an enumerated integer-value that represents the available various measurement types. utilization(1) - The ratio of current usage to the maximum capacity the entity can handle bitInputRate(2) - Input bit rate bitOutputRate(3) - Output bit rate bitDropRate(4) - Drop bit rate packetInputRate(5) - Input packet rate packetOutputRate(6) - Output packet rate packetDropRate(7) - Drop packet rate"


class CiscoEntPerfInterval(TextualConvention, Integer32):
    status = "current"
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
        *(("current", 1),
          ("oneMinute", 2),
          ("fiveMinutes", 3),
          ("fifteenMinutes", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an enumerated integer-value that represents the available interval values for which the periodic statistics are to be collected. current (1) - Current interval to collect statistics. In case of any entity which only start collecting statistics from last 5/10 seconds then the entity can choose this interval oneMinute (2) - Interval to collect last 1 minute statistics fiveMinutes (3) - Interval to collect last 5 minutes statistics fifteenMinutes (4) - Interval to collect last 15 minutes statistics"


class CiscoEntPerfHistInterval(TextualConvention, Integer32):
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
        *(("oneMinute", 1),
          ("fiveMinutes", 2),
          ("fifteenMinutes", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an enumerated integer-value that represents the available interval values for which the historic performance statistics are to be collected. oneMinute (1) - Last 1 minute statistics fiveMinutes (2) - Last 5 minutes statistics fifteenMinutes (3) - Last 15 minutes statistics"


class CiscoEntPerfIntervalAlgo(TextualConvention, Integer32):
    status = "current"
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
        *(("unknown", 1),
          ("other", 2),
          ("current", 3),
          ("algoSMA", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an enumerated integer-value that represents the method used to calculate the specific interval data. unknown (1) - The calculation method is unknown other (2) - The calculation method is not list in this enumeration. current (3) - This is current data algoSMA (4) - Simple Moving Average over the specified interval"


# MIB Managed Objects in the order of their OIDs

_CiscoEntityPerformanceMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoEntityPerformanceMIBNotifs = _CiscoEntityPerformanceMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 0)
)
_CiscoEntityPerformanceMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEntityPerformanceMIBObjects = _CiscoEntityPerformanceMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1)
)
_CepEntityTable_Object = MibTable
cepEntityTable = _CepEntityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 1)
)
if mibBuilder.loadTexts:
    cepEntityTable.setStatus("current")
if mibBuilder.loadTexts:
    cepEntityTable.setDescription("This table maintains the specific performance information for each physical entity, which supports performance monitoring. An agent creates a conceptual row to this table corresponding to a physical entity upon detection of a physical entity supporting the performance monitoring. An agent destroys a conceptual row from this table corresponding to a physical entity upon removal of the physical entity.")
_CepEntityEntry_Object = MibTableRow
cepEntityEntry = _CepEntityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 1, 1)
)
cepEntityEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cepEntityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cepEntityEntry.setDescription("A conceptual row in the cepEntityTable. There is an entry in this table for each entity which supports performance monitoring, as defined by a value of entPhysicalIndex.")
_CepEntityNumReloads_Type = Counter32
_CepEntityNumReloads_Object = MibTableColumn
cepEntityNumReloads = _CepEntityNumReloads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 1, 1, 1),
    _CepEntityNumReloads_Type()
)
cepEntityNumReloads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepEntityNumReloads.setStatus("current")
if mibBuilder.loadTexts:
    cepEntityNumReloads.setUnits("reloads")
if mibBuilder.loadTexts:
    cepEntityNumReloads.setDescription("This object provides the number of times the entity is reloaded, since the entity host is up.")
_CepEntityLastReloadTime_Type = DateAndTime
_CepEntityLastReloadTime_Object = MibTableColumn
cepEntityLastReloadTime = _CepEntityLastReloadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 1, 1, 2),
    _CepEntityLastReloadTime_Type()
)
cepEntityLastReloadTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepEntityLastReloadTime.setStatus("current")
if mibBuilder.loadTexts:
    cepEntityLastReloadTime.setDescription("This object provides the entity last reload time.")
_CepConfigTable_Object = MibTable
cepConfigTable = _CepConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 2)
)
if mibBuilder.loadTexts:
    cepConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cepConfigTable.setDescription("This table maintains the performance configuration information for each physical entity at various performance time intervals such as current, 1 minute, etc. An agent creates a conceptual row to this table corresponding to a physical entity for each supported performance measurement and a performance interval upon detection. The agent destroys a conceptual row from this table corresponding to a physical entity for a specific performance measurement and an interval upon removal of the physical entity.")
_CepConfigEntry_Object = MibTableRow
cepConfigEntry = _CepConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 2, 1)
)
cepConfigEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigInterval"),
    (0, "CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigPerfType"),
)
if mibBuilder.loadTexts:
    cepConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cepConfigEntry.setDescription("A conceptual row in the cepConfigTable. There is an entry in this table for each entity by a value of entPhysicalIndex, the supported performance time interval by a value of cepConfigInterval, and the supported performance type by a value of cepConfigPerfType.")
_CepConfigInterval_Type = CiscoEntPerfInterval
_CepConfigInterval_Object = MibTableColumn
cepConfigInterval = _CepConfigInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 2, 1, 1),
    _CepConfigInterval_Type()
)
cepConfigInterval.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cepConfigInterval.setStatus("current")
if mibBuilder.loadTexts:
    cepConfigInterval.setDescription("This object identifies the time interval for which the performance configuration being applied. The interval values can be current, 1 minute, etc. as specified in the CiscoEntPerfInterval.")
_CepConfigPerfType_Type = CiscoEntPerfType
_CepConfigPerfType_Object = MibTableColumn
cepConfigPerfType = _CepConfigPerfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 2, 1, 2),
    _CepConfigPerfType_Type()
)
cepConfigPerfType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cepConfigPerfType.setStatus("current")
if mibBuilder.loadTexts:
    cepConfigPerfType.setDescription("This object identifies the performance measurement type for which the performance configuration being applied.")
_CepConfigPerfRange_Type = CiscoEntPerfRange
_CepConfigPerfRange_Object = MibTableColumn
cepConfigPerfRange = _CepConfigPerfRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 2, 1, 3),
    _CepConfigPerfRange_Type()
)
cepConfigPerfRange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepConfigPerfRange.setStatus("current")
if mibBuilder.loadTexts:
    cepConfigPerfRange.setDescription("This object indicates the range used by the performance configuration objects such as cepConfigRisingThreshold, etc. for the specific performance measurement type.")
_CepConfigRisingThreshold_Type = CiscoEntPerfMeasurement
_CepConfigRisingThreshold_Object = MibTableColumn
cepConfigRisingThreshold = _CepConfigRisingThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 2, 1, 4),
    _CepConfigRisingThreshold_Type()
)
cepConfigRisingThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cepConfigRisingThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cepConfigRisingThreshold.setDescription("This object contains the rising threshold value for a specific performance measurement type at a specific performance time interval. The value of this object must be greater than cepConfigFallingThreshold. The supported range of this object can be identified by the object 'cepConfigPerfRange'. The value of zero indicates that no comparison is being made between the cepStatsMeasurement object value and the threshold value, therefore no event action will be generated.")
_CepConfigFallingThreshold_Type = CiscoEntPerfMeasurement
_CepConfigFallingThreshold_Object = MibTableColumn
cepConfigFallingThreshold = _CepConfigFallingThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 2, 1, 5),
    _CepConfigFallingThreshold_Type()
)
cepConfigFallingThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cepConfigFallingThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cepConfigFallingThreshold.setDescription("This object contains the falling threshold value for a specific performance measurement type at a specific performance interval. The value of this object must be less than cepConfigRisingThreshold. The supported range of this object can be identified by the object 'cepConfigPerfRange'. The value of zero indicates that no comparison is being made between the cepStatsMeasurement object value and the threshold value, therefore no event action will be generated.")


class _CepConfigThresholdNotifEnabled_Type(TruthValue):
    """Custom type cepConfigThresholdNotifEnabled based on TruthValue"""
    defaultValue = 2


_CepConfigThresholdNotifEnabled_Type.__name__ = "TruthValue"
_CepConfigThresholdNotifEnabled_Object = MibTableColumn
cepConfigThresholdNotifEnabled = _CepConfigThresholdNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 2, 1, 6),
    _CepConfigThresholdNotifEnabled_Type()
)
cepConfigThresholdNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cepConfigThresholdNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cepConfigThresholdNotifEnabled.setDescription("This object provides the control to the threshold notification for a specific entity performance type at a specific interval. The notification will be sent based on this object value and the global object 'cepThresholdNotifEnabled'. The following table would explain when the notification would be generated. cepThresholdNotifEnabled cepConfigThresholdNotifEnabled Notify ======================== ============================== ====== true true Yes true false No false true No false false No")
_CepStatsTable_Object = MibTable
cepStatsTable = _CepStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 3)
)
if mibBuilder.loadTexts:
    cepStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cepStatsTable.setDescription("This table maintains entity running performance, which are collected at various performance intervals. An agent creates a conceptual row to this table corresponding to a physical entity for each supported performance measurement and a performance interval upon detection. The agent destroys a conceptual row from this table corresponding to a physical entity for a specific performance measurement and an interval upon removal of the physical entity.")
_CepStatsEntry_Object = MibTableRow
cepStatsEntry = _CepStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 3, 1)
)
cepStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigInterval"),
    (0, "CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigPerfType"),
)
if mibBuilder.loadTexts:
    cepStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cepStatsEntry.setDescription("A conceptual row in the cepStatsTable. There is an entry in this table for each entity by a value of entPhysicalIndex, the supported performance time interval by a value of cepConfigInterval, and the supported performance type by a value of cepConfigPerfType.")
_CepStatsAlgorithm_Type = CiscoEntPerfIntervalAlgo
_CepStatsAlgorithm_Object = MibTableColumn
cepStatsAlgorithm = _CepStatsAlgorithm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 3, 1, 1),
    _CepStatsAlgorithm_Type()
)
cepStatsAlgorithm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepStatsAlgorithm.setStatus("current")
if mibBuilder.loadTexts:
    cepStatsAlgorithm.setDescription("This object provides the algorithm used to calculate the entity performance statistics over the specified interval.")
_CepStatsMeasurement_Type = CiscoEntPerfMeasurement
_CepStatsMeasurement_Object = MibTableColumn
cepStatsMeasurement = _CepStatsMeasurement_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 3, 1, 2),
    _CepStatsMeasurement_Type()
)
cepStatsMeasurement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepStatsMeasurement.setStatus("current")
if mibBuilder.loadTexts:
    cepStatsMeasurement.setDescription("This object provides a specific performance measurement of the entity over the specified interval. The range of this object can be identified by the object 'cepConfigPerfRange'.")
_CepEntityIntervalTable_Object = MibTable
cepEntityIntervalTable = _CepEntityIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 4)
)
if mibBuilder.loadTexts:
    cepEntityIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    cepEntityIntervalTable.setDescription("This table maintains the interval information for each entity at various interval period. An agent creates a conceptual row to this table corresponding to a physical entity upon detection of a physical entity supporting the specific performance interval statistics collection. An agent destroys a conceptual row from this table corresponding to a physical entity upon removal of the physical entity.")
_CepEntityIntervalEntry_Object = MibTableRow
cepEntityIntervalEntry = _CepEntityIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 4, 1)
)
cepEntityIntervalEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-PERFORMANCE-MIB", "cepHistInterval"),
)
if mibBuilder.loadTexts:
    cepEntityIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cepEntityIntervalEntry.setDescription("A conceptual row in the cepEntityIntervalTable. There is an entry in this table for each entity by a value of entPhysicalIndex, and the supported performance history time interval by a value of cepHistInterval.")
_CepHistInterval_Type = CiscoEntPerfHistInterval
_CepHistInterval_Object = MibTableColumn
cepHistInterval = _CepHistInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 4, 1, 1),
    _CepHistInterval_Type()
)
cepHistInterval.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cepHistInterval.setStatus("current")
if mibBuilder.loadTexts:
    cepHistInterval.setDescription("This object identifies the time interval for which the performance history being applied. The interval values can be 1 minute, 5 minutes, etc. as specified in the CiscoEntPerfHistInterval.")


class _CepIntervalTimeElapsed_Type(Unsigned32):
    """Custom type cepIntervalTimeElapsed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_CepIntervalTimeElapsed_Type.__name__ = "Unsigned32"
_CepIntervalTimeElapsed_Object = MibTableColumn
cepIntervalTimeElapsed = _CepIntervalTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 4, 1, 2),
    _CepIntervalTimeElapsed_Type()
)
cepIntervalTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepIntervalTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    cepIntervalTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    cepIntervalTimeElapsed.setDescription("This object provides the number of seconds that have elapsed since the beginning of the chosen interval on this entity. If for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value for the chosen interval. For example: Interval Maximum value ======== ============= 15 minutes 899 5 minutes 299 1 minutes 59")


class _CepValidIntervalCount_Type(Unsigned32):
    """Custom type cepValidIntervalCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CepValidIntervalCount_Type.__name__ = "Unsigned32"
_CepValidIntervalCount_Object = MibTableColumn
cepValidIntervalCount = _CepValidIntervalCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 4, 1, 3),
    _CepValidIntervalCount_Type()
)
cepValidIntervalCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepValidIntervalCount.setStatus("current")
if mibBuilder.loadTexts:
    cepValidIntervalCount.setDescription("This object provides the number of completed intervals for which valid entity performance data has been collected for the chosen interval. The value will be 96 unless the entity was brought online within the last 1.36/8/24 hours for 1/5/15 minutes interval respectively, in which case the value will be the number of completed 1/5/15 minute intervals since the entity has been online.")
_CepIntervalStatsTable_Object = MibTable
cepIntervalStatsTable = _CepIntervalStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 5)
)
if mibBuilder.loadTexts:
    cepIntervalStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cepIntervalStatsTable.setDescription("This table contains specific performance statistics collected by each entity over the specified interval. The table has the maximum of 96 buckets for all the supported intervals. The following table would list the total hours of history maintained for various intervals. Intervals (minutes) Buckets History ========= ======= ======= 15 96 24 hours 5 96 8 hours 1 96 1 hour 36 minutes An agent creates a conceptual row to this table corresponding to a physical entity upon detection of a physical entity supporting the specific performance statistics for a specific interval. An agent destroys a conceptual row from this table corresponding to a physical entity upon removal of the physical entity. The support for 15-minutes interval history is required for all the entities supporting performance data. However, the support for 1-minute and 5-minutes interval history for entities are optional and at the descretion of the device supporting the performance monitoring.")
_CepIntervalStatsEntry_Object = MibTableRow
cepIntervalStatsEntry = _CepIntervalStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 5, 1)
)
cepIntervalStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-PERFORMANCE-MIB", "cepHistInterval"),
    (0, "CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigPerfType"),
    (0, "CISCO-ENTITY-PERFORMANCE-MIB", "cepIntervalNumber"),
)
if mibBuilder.loadTexts:
    cepIntervalStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cepIntervalStatsEntry.setDescription("A conceptual row in the cepIntervalStatsTable. There is an entry in this table for each entity by a value of entPhysicalIndex, the supported performance history time interval by a value of cepHistInterval, the supported performance statistics by a value of cepConfigPerfType and the interval number by a value of cepIntervalNumber.")


class _CepIntervalNumber_Type(Unsigned32):
    """Custom type cepIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CepIntervalNumber_Type.__name__ = "Unsigned32"
_CepIntervalNumber_Object = MibTableColumn
cepIntervalNumber = _CepIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 5, 1, 1),
    _CepIntervalNumber_Type()
)
cepIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cepIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cepIntervalNumber.setDescription("An interval number between 1 and 96, where 1 is the most recently completed interval and 96 is the least recently completed interval. For example, if it is 15 minutes interval history, then the 96 is the interval number completed 23 hours and 45 minutes prior to interval 1.")
_CepIntervalStatsValidData_Type = TruthValue
_CepIntervalStatsValidData_Object = MibTableColumn
cepIntervalStatsValidData = _CepIntervalStatsValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 5, 1, 2),
    _CepIntervalStatsValidData_Type()
)
cepIntervalStatsValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepIntervalStatsValidData.setStatus("current")
if mibBuilder.loadTexts:
    cepIntervalStatsValidData.setDescription("This object indicates whether the performance statistics for this interval is valid. The value 'true' means the performance statistics is valid, otherwise the performance statistics is invalid for the interval.")
_CepIntervalStatsRange_Type = CiscoEntPerfRange
_CepIntervalStatsRange_Object = MibTableColumn
cepIntervalStatsRange = _CepIntervalStatsRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 5, 1, 3),
    _CepIntervalStatsRange_Type()
)
cepIntervalStatsRange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepIntervalStatsRange.setStatus("current")
if mibBuilder.loadTexts:
    cepIntervalStatsRange.setDescription("This object provides the range information for the object 'cepIntervalStatsMeasurement'.")
_CepIntervalStatsMeasurement_Type = CiscoEntPerfMeasurement
_CepIntervalStatsMeasurement_Object = MibTableColumn
cepIntervalStatsMeasurement = _CepIntervalStatsMeasurement_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 5, 1, 4),
    _CepIntervalStatsMeasurement_Type()
)
cepIntervalStatsMeasurement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepIntervalStatsMeasurement.setStatus("current")
if mibBuilder.loadTexts:
    cepIntervalStatsMeasurement.setDescription("This object provides the specific performance statistics of an entity over the specified interval. The range of this object can be identified by object 'cepIntervalStatsRange'.")
_CepIntervalStatsCreateTime_Type = TimeStamp
_CepIntervalStatsCreateTime_Object = MibTableColumn
cepIntervalStatsCreateTime = _CepIntervalStatsCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 5, 1, 5),
    _CepIntervalStatsCreateTime_Type()
)
cepIntervalStatsCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepIntervalStatsCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    cepIntervalStatsCreateTime.setDescription("This object provides the time stamp at which the specific performance statistics gets created.")
_CiscoEntityPerformanceMIBNotifObjects_ObjectIdentity = ObjectIdentity
ciscoEntityPerformanceMIBNotifObjects = _CiscoEntityPerformanceMIBNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 6)
)


class _CepThresholdNotifEnabled_Type(TruthValue):
    """Custom type cepThresholdNotifEnabled based on TruthValue"""
    defaultValue = 2


_CepThresholdNotifEnabled_Type.__name__ = "TruthValue"
_CepThresholdNotifEnabled_Object = MibScalar
cepThresholdNotifEnabled = _CepThresholdNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 6, 1),
    _CepThresholdNotifEnabled_Type()
)
cepThresholdNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cepThresholdNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cepThresholdNotifEnabled.setDescription("This object controls the entity performance measurement rising/falling threshold notification. When this object contains a value of 'true', then generation of entity rising/falling threshold notification is enabled. If this object contains a value of 'false', then generation of entity rising/falling threshold notification is disabled. The generation of the rising/falling threshold depends on this global value as well as the object 'cepConfigThresholdNotifEnabled' present in cepConfigTable.")


class _CepThroughputNotifEnabled_Type(TruthValue):
    """Custom type cepThroughputNotifEnabled based on TruthValue"""
    defaultValue = 2


_CepThroughputNotifEnabled_Type.__name__ = "TruthValue"
_CepThroughputNotifEnabled_Object = MibScalar
cepThroughputNotifEnabled = _CepThroughputNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 6, 2),
    _CepThroughputNotifEnabled_Type()
)
cepThroughputNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cepThroughputNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cepThroughputNotifEnabled.setDescription("This object controls throughput rate notification. When this object contains a value 'true', then generation of cepThroughputNotif is enabled. If this object contains a value 'false', then generation of cepThroughputNotif is disabled.")
_CepThroughputTable_Object = MibTable
cepThroughputTable = _CepThroughputTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 7)
)
if mibBuilder.loadTexts:
    cepThroughputTable.setStatus("current")
if mibBuilder.loadTexts:
    cepThroughputTable.setDescription("This table maintains the specific throughput information for each physical entity, which supports throughput monitoring. An agent creates a conceptual row to this table corresponding to a physical entity upon detection of a physical entity supporting the throughput monitoring. An agent destroys a conceptual row from this table corresponding to a physical entity upon removal of the physical entity.")
_CepThroughputEntry_Object = MibTableRow
cepThroughputEntry = _CepThroughputEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 7, 1)
)
cepThroughputEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cepThroughputEntry.setStatus("current")
if mibBuilder.loadTexts:
    cepThroughputEntry.setDescription("A conceptual row in the cepThroughputTable. There is an entry in this table for each entity which supports throughput monitoring, as defined by a value of entPhysicalIndex.")
_CepThroughputLicensedBW_Type = Counter64
_CepThroughputLicensedBW_Object = MibTableColumn
cepThroughputLicensedBW = _CepThroughputLicensedBW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 7, 1, 1),
    _CepThroughputLicensedBW_Type()
)
cepThroughputLicensedBW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepThroughputLicensedBW.setStatus("current")
if mibBuilder.loadTexts:
    cepThroughputLicensedBW.setUnits("bits per second")
if mibBuilder.loadTexts:
    cepThroughputLicensedBW.setDescription("This object represents the bandwidth for installed throughput license of the entity.")


class _CepThroughputLevel_Type(Integer32):
    """Custom type cepThroughputLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("warning", 2),
          ("exceed", 3))
    )


_CepThroughputLevel_Type.__name__ = "Integer32"
_CepThroughputLevel_Object = MibTableColumn
cepThroughputLevel = _CepThroughputLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 7, 1, 2),
    _CepThroughputLevel_Type()
)
cepThroughputLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepThroughputLevel.setStatus("current")
if mibBuilder.loadTexts:
    cepThroughputLevel.setDescription("This object represents the current throughput level for installed throughput license of the entity. normal (1) - Throughput usage is normal warning (2) - Throughput usage has crossed the configured threshold limit exceed (3) - Throughput usage has exceeded the total licensed bandwidth")


class _CepThroughputInterval_Type(Integer32):
    """Custom type cepThroughputInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 86400),
    )


_CepThroughputInterval_Type.__name__ = "Integer32"
_CepThroughputInterval_Object = MibTableColumn
cepThroughputInterval = _CepThroughputInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 7, 1, 3),
    _CepThroughputInterval_Type()
)
cepThroughputInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cepThroughputInterval.setStatus("current")
if mibBuilder.loadTexts:
    cepThroughputInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cepThroughputInterval.setDescription("The object represents the configured time interval at which the cepThroughputLevel is checked for this entity.")


class _CepThroughputThreshold_Type(Integer32):
    """Custom type cepThroughputThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(75, 95),
    )


_CepThroughputThreshold_Type.__name__ = "Integer32"
_CepThroughputThreshold_Object = MibTableColumn
cepThroughputThreshold = _CepThroughputThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 7, 1, 4),
    _CepThroughputThreshold_Type()
)
cepThroughputThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cepThroughputThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cepThroughputThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    cepThroughputThreshold.setDescription("The object represents the configured throughput threshold for this entity.")
_CepThroughputAvgRate_Type = Counter64
_CepThroughputAvgRate_Object = MibTableColumn
cepThroughputAvgRate = _CepThroughputAvgRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 1, 7, 1, 5),
    _CepThroughputAvgRate_Type()
)
cepThroughputAvgRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cepThroughputAvgRate.setStatus("current")
if mibBuilder.loadTexts:
    cepThroughputAvgRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    cepThroughputAvgRate.setDescription("The object represents the average throughput rate in the interval cepThroughputInterval for this entity.")
_CiscoEntityPerformanceMIBConform_ObjectIdentity = ObjectIdentity
ciscoEntityPerformanceMIBConform = _CiscoEntityPerformanceMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2)
)
_CiscoEntityPerformanceMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEntityPerformanceMIBCompliances = _CiscoEntityPerformanceMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 1)
)
_CiscoEntityPerformanceMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEntityPerformanceMIBGroups = _CiscoEntityPerformanceMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 2)
)

# Managed Objects groups

ciscoEntityPerformanceMIBEntityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 2, 1)
)
ciscoEntityPerformanceMIBEntityGroup.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepEntityNumReloads"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepEntityLastReloadTime"))
)
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBEntityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBEntityGroup.setDescription("This group contains collection of entity information objects.")

ciscoEntityPerformanceMIBConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 2, 2)
)
ciscoEntityPerformanceMIBConfigGroup.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigRisingThreshold"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigFallingThreshold"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigPerfRange"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigThresholdNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBConfigGroup.setDescription("This group contains collection of configuration objects related to performance.")

ciscoEntityPerformanceMIBPerfStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 2, 3)
)
ciscoEntityPerformanceMIBPerfStatsGroup.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepStatsAlgorithm"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepStatsMeasurement"))
)
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBPerfStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBPerfStatsGroup.setDescription("This group contains collection of performance statistics information objects.")

ciscoEntityPerformanceMIBEntityIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 2, 4)
)
ciscoEntityPerformanceMIBEntityIntervalGroup.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepIntervalTimeElapsed"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepValidIntervalCount"))
)
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBEntityIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBEntityIntervalGroup.setDescription("This group contains collection of performance interval data objects.")

ciscoEntityPerformanceMIBIntervalStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 2, 5)
)
ciscoEntityPerformanceMIBIntervalStatsGroup.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepIntervalStatsValidData"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepIntervalStatsMeasurement"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepIntervalStatsCreateTime"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepIntervalStatsRange"))
)
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBIntervalStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBIntervalStatsGroup.setDescription("This group contains collection of performance interval statistics objects.")

ciscoEntityPerformanceMIBNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 2, 6)
)
ciscoEntityPerformanceMIBNotifControlGroup.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepThresholdNotifEnabled"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepThroughputNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBNotifControlGroup.setDescription("This group contains collection of notification control objects.")

ciscoEntityPerformanceMIBThroughputGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 2, 8)
)
ciscoEntityPerformanceMIBThroughputGroup.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepThroughputLicensedBW"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepThroughputLevel"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepThroughputInterval"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepThroughputThreshold"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepThroughputAvgRate"))
)
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBThroughputGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBThroughputGroup.setDescription("This group contains collection of throughput rate objects.")


# Notification objects

cepPerfThreshRisingEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 0, 1)
)
cepPerfThreshRisingEvent.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigPerfRange"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigRisingThreshold"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepStatsMeasurement"))
)
if mibBuilder.loadTexts:
    cepPerfThreshRisingEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cepPerfThreshRisingEvent.setDescription("A notification indicating that the specific performance measurement is rising the configured threshold on this physical entity at a specific performance interval. This notification will be sent, whenever the cepStatsMeasurement is equal to or above the cepConfigRisingThreshold for a specific performance measurement at a specific interval and the notification control objects are enabled. An agent may throttle the generation of consecutive cepPerfThreshRisingEvent notification so that there is at least a five second (suggested default) gap between notification for an entity of specific performance measurement type at a specific interval.")

cepPerfThreshFallingEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 0, 2)
)
cepPerfThreshFallingEvent.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigPerfRange"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepConfigFallingThreshold"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepStatsMeasurement"))
)
if mibBuilder.loadTexts:
    cepPerfThreshFallingEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cepPerfThreshFallingEvent.setDescription("A notification indicating that the specific performance measurement is falling the configured threshold on this physical entity at a specific performance interval. This notification will be sent, whenever the cepStatsMeasurement is equal to or below the cepConfigFallingThreshold for a specific performance measurement at a specific interval and the notification control objects are enabled. An agent may throttle the generation of consecutive cepPerfThreshFallingEvent notification so that there is at least a five second (suggested default) gap between notification for an entity of specific performance measurement type at a specific interval.")

cepThroughputNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 0, 3)
)
cepThroughputNotif.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepThroughputLicensedBW"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepThroughputLevel"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepThroughputAvgRate"))
)
if mibBuilder.loadTexts:
    cepThroughputNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cepThroughputNotif.setDescription("A notification indicating that the average throughput rate for the configured interval has exceeded the threshold or reached maximum bandwidth allowed. This notification will be sent, whenever the cepThroughputLevel object has the value warning(2) or exceed(3). The condition for trap generation will be checked in every cepThroughputInterval. cepThroughputNotif with ceqfpThrougputLevel as warning(2) indicates that average throughput rate has crossed the configured threshold. cepThroughputNotif with cepThrougputLevel as exceed(3) indicates that average throughput rate has reached maximum licensed bandwidth.")


# Notifications groups

ciscoEntityPerformanceMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 2, 7)
)
ciscoEntityPerformanceMIBNotificationGroup.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "cepPerfThreshRisingEvent"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepPerfThreshFallingEvent"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "cepThroughputNotif"))
)
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBNotificationGroup.setDescription("This group contains collection of performance notification objects.")


# Agent capabilities


# Module compliance

ciscoEntityPerformanceMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 756, 2, 1, 1)
)
ciscoEntityPerformanceMIBCompliance.setObjects(
      *(("CISCO-ENTITY-PERFORMANCE-MIB", "ciscoEntityPerformanceMIBEntityGroup"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "ciscoEntityPerformanceMIBConfigGroup"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "ciscoEntityPerformanceMIBNotificationGroup"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "ciscoEntityPerformanceMIBPerfStatsGroup"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "ciscoEntityPerformanceMIBIntervalStatsGroup"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "ciscoEntityPerformanceMIBNotifControlGroup"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "ciscoEntityPerformanceMIBEntityIntervalGroup"),
        ("CISCO-ENTITY-PERFORMANCE-MIB", "ciscoEntityPerformanceMIBThroughputGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntityPerformanceMIBCompliance.setDescription("The compliance statement for CISCO-ENTITY-PERFORMANCE-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-PERFORMANCE-MIB",
    **{"CiscoEntPerfMeasurement": CiscoEntPerfMeasurement,
       "CiscoEntPerfRange": CiscoEntPerfRange,
       "CiscoEntPerfType": CiscoEntPerfType,
       "CiscoEntPerfInterval": CiscoEntPerfInterval,
       "CiscoEntPerfHistInterval": CiscoEntPerfHistInterval,
       "CiscoEntPerfIntervalAlgo": CiscoEntPerfIntervalAlgo,
       "ciscoEntityPerformanceMIB": ciscoEntityPerformanceMIB,
       "ciscoEntityPerformanceMIBNotifs": ciscoEntityPerformanceMIBNotifs,
       "cepPerfThreshRisingEvent": cepPerfThreshRisingEvent,
       "cepPerfThreshFallingEvent": cepPerfThreshFallingEvent,
       "cepThroughputNotif": cepThroughputNotif,
       "ciscoEntityPerformanceMIBObjects": ciscoEntityPerformanceMIBObjects,
       "cepEntityTable": cepEntityTable,
       "cepEntityEntry": cepEntityEntry,
       "cepEntityNumReloads": cepEntityNumReloads,
       "cepEntityLastReloadTime": cepEntityLastReloadTime,
       "cepConfigTable": cepConfigTable,
       "cepConfigEntry": cepConfigEntry,
       "cepConfigInterval": cepConfigInterval,
       "cepConfigPerfType": cepConfigPerfType,
       "cepConfigPerfRange": cepConfigPerfRange,
       "cepConfigRisingThreshold": cepConfigRisingThreshold,
       "cepConfigFallingThreshold": cepConfigFallingThreshold,
       "cepConfigThresholdNotifEnabled": cepConfigThresholdNotifEnabled,
       "cepStatsTable": cepStatsTable,
       "cepStatsEntry": cepStatsEntry,
       "cepStatsAlgorithm": cepStatsAlgorithm,
       "cepStatsMeasurement": cepStatsMeasurement,
       "cepEntityIntervalTable": cepEntityIntervalTable,
       "cepEntityIntervalEntry": cepEntityIntervalEntry,
       "cepHistInterval": cepHistInterval,
       "cepIntervalTimeElapsed": cepIntervalTimeElapsed,
       "cepValidIntervalCount": cepValidIntervalCount,
       "cepIntervalStatsTable": cepIntervalStatsTable,
       "cepIntervalStatsEntry": cepIntervalStatsEntry,
       "cepIntervalNumber": cepIntervalNumber,
       "cepIntervalStatsValidData": cepIntervalStatsValidData,
       "cepIntervalStatsRange": cepIntervalStatsRange,
       "cepIntervalStatsMeasurement": cepIntervalStatsMeasurement,
       "cepIntervalStatsCreateTime": cepIntervalStatsCreateTime,
       "ciscoEntityPerformanceMIBNotifObjects": ciscoEntityPerformanceMIBNotifObjects,
       "cepThresholdNotifEnabled": cepThresholdNotifEnabled,
       "cepThroughputNotifEnabled": cepThroughputNotifEnabled,
       "cepThroughputTable": cepThroughputTable,
       "cepThroughputEntry": cepThroughputEntry,
       "cepThroughputLicensedBW": cepThroughputLicensedBW,
       "cepThroughputLevel": cepThroughputLevel,
       "cepThroughputInterval": cepThroughputInterval,
       "cepThroughputThreshold": cepThroughputThreshold,
       "cepThroughputAvgRate": cepThroughputAvgRate,
       "ciscoEntityPerformanceMIBConform": ciscoEntityPerformanceMIBConform,
       "ciscoEntityPerformanceMIBCompliances": ciscoEntityPerformanceMIBCompliances,
       "ciscoEntityPerformanceMIBCompliance": ciscoEntityPerformanceMIBCompliance,
       "ciscoEntityPerformanceMIBGroups": ciscoEntityPerformanceMIBGroups,
       "ciscoEntityPerformanceMIBEntityGroup": ciscoEntityPerformanceMIBEntityGroup,
       "ciscoEntityPerformanceMIBConfigGroup": ciscoEntityPerformanceMIBConfigGroup,
       "ciscoEntityPerformanceMIBPerfStatsGroup": ciscoEntityPerformanceMIBPerfStatsGroup,
       "ciscoEntityPerformanceMIBEntityIntervalGroup": ciscoEntityPerformanceMIBEntityIntervalGroup,
       "ciscoEntityPerformanceMIBIntervalStatsGroup": ciscoEntityPerformanceMIBIntervalStatsGroup,
       "ciscoEntityPerformanceMIBNotifControlGroup": ciscoEntityPerformanceMIBNotifControlGroup,
       "ciscoEntityPerformanceMIBNotificationGroup": ciscoEntityPerformanceMIBNotificationGroup,
       "ciscoEntityPerformanceMIBThroughputGroup": ciscoEntityPerformanceMIBThroughputGroup}
)
