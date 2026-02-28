# SNMP MIB module (CISCO-ENTITY-PFE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-PFE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:32 2026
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

(PhysicalIndex,
 entPhysicalIndex) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex",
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
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoEntityPfeMib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 265)
)
if mibBuilder.loadTexts:
    ciscoEntityPfeMib.setRevisions(
        ("2002-11-27 16:00",)
    )
if mibBuilder.loadTexts:
    ciscoEntityPfeMib.setLastUpdated("200211271600Z")
if mibBuilder.loadTexts:
    ciscoEntityPfeMib.setOrganization("Cisco System, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityPfeMib.setContactInfo("Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityPfeMib.setDescription("The Packet Forwarding Engine technology are Cisco developed Network Processors, which accelerates certain features in order to provide better network performance. An agent uses this MIB to monitor the performance history on any active PFE pipeline listed in the ENTITY-MIB (RFC 2737) entPhysicalTable. This monitoring is via measurement periods of actual, 1-minute, 5-minutes and 15-minutes. For the 1-minute and 5-minute measurement periods, perfor- mance statistics are calculated and displayed based on pre- vious 1 minute and 5 minute respectively. For the 15-minute period, the performance statistics are accumulated in fifteen minute intervals. At any one time, an agent maintains one current (incomplete) interval and up to 96 completed intervals (24 hours worth). Fewer than 96 intervals of data will be available if the agent has been restarted within the last 24 hours. In addition, there is a rolling 24-hour total of each performance statistic. There is no requirement for an agent to ensure fixed rela- tionship between the start of a fifteen minute interval and any wall clock; however some agents may align the fifteen minute intervals with quarter hours.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CurrentUtilization(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "A percentage value that represent the actual utilization performance measurement."


class CurrentEfficiency(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "A percentage value that represents the actual efficiency performance measurement."


class IntervalUtilization(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "A percentage value that represents the utilization perfor- mance measurement in a previous 15 minute measurement interval. In the case where the agent has no valid data available for a particular interval the corresponding object instance is not available and upon a retrieval request a corresponding error message shall be returned to indicate that this instance does not exist (for example, a noSuchObject error for SNMPv1 and a noSuchInstance for SNMPv2 GET operation). In a system supporting a history of n intervals with IntervalUtilization(1) and IntervalUtilization(n) the most and least recent intervals respectively, the following proce- dure is used to update the intervals at end of a 15 minute interval: - discard the value of IntervalUtilization(n) - the value of IntervalUtilization(i) becomes that of IntervalUtilization(i-1) for n >= i > 1 - the value of IntervalUtilization(1) becomes that of current 15-minute %utilization."


class IntervalEfficiency(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "A percentage value that represents the efficiency performance measurement in a previous 15 minute measurement interval. In the case where the agent has no valid data available for a particular interval the corresponding object instance is not available and upon a retrieval request a corresponding error message shall be returned to indicate that this instance does not exist (for example, a noSuchObject error for SNMPv1 and a noSuchInstance for SNMPv2 GET operation). In a system supporting a history of n intervals with IntervalEfficiency(1) and IntervalEfficiency(n) the most and least recent intervals respectively, the following procedure is used to update the intervals at end of a 15 minute inter- val: - discard the value of IntervalEfficiency(n) - the value of IntervalEfficiency(i) becomes that of IntervalEfficiency(i-1) for n >= i > 1 - the value of IntervalEfficiency(1) becomes that of currente 15-minute %efficiency."


class TotalUtilization(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "A percentage value that represents the total running utili- zation performance measurements."


class TotalEfficiency(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "A percentage value that represents the total running Effi- ciency performance measurements."


class Percentage(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "A percentage value."


class EventType(TextualConvention, Integer32):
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
        *(("none", 1),
          ("log", 2),
          ("notify", 3),
          ("logAndNotify", 4))
    )

    if mibBuilder.loadTexts:
        description = "Type of action to execute when an event occurs. 'none' Neither log an entry in the cePfeHistTable, nor sent out an SNMP notification. 'log' Create a cePfeHistTable entry, but do not sent out an SNMP notification. 'notify' Sent out an SNMP notification, but do not create a log entry in the cePfeHistTable. 'logAndNotify' Both create a log entry in the cePfeHistTable and sent out an SNMP notification."


class HistEventType(TextualConvention, Integer32):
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
        *(("thldUtilizationEvent", 1),
          ("thldEfficiencyEvent", 2),
          ("thld1MinUtilizationEvent", 3),
          ("thld1MinEfficiencyEvent", 4),
          ("thld5MinUtilizationEvent", 5),
          ("thld5MinEfficiencyEvent", 6),
          ("restartEvent", 7))
    )

    if mibBuilder.loadTexts:
        description = "Type of event that has occurred. 'thldUtilizationEvent' This event is generated if the cePfePerfCurrentUtilization, at the time of sampling, becomes greater than or equal to the cePfePerfThldUtilization. 'thldEfficiencyEvent' This event is generated if the cePfePerfCurrentEfficiency, at the time of sampling, becomes less than or equal to the cePfePerfThldEfficiency. 'thld1MinUtilizationEvent' This event is generated if the cePfePerfCurrent1MinUtilization, at the time of sampling, becomes greater than or equal to the cePfePerfThld1MinUtilization. 'thld1MinEfficiencyEvent' This event is generated if the cePfePerfCurrent1MinEfficiency, at the time of sampling, becomes less than or equal to the cePfePerfThld1MinEfficiency. 'thld5MinUtilizationEvent' This event is generated if the cePfePerfCurrent5MinUtilization, at the time of sampling, becomes greater than or equal to the cePfePerfThld5MinUtilization. 'thld5MinEfficiencyEvent' This event is generated if the cePfePerfCurrent5MinEfficiency, at the time of sampling, becomes less than or equal to the cePfePerfThld5MinEfficiency. 'restartEvent' This event is generated every time the processor gets restarted."


# MIB Managed Objects in the order of their OIDs

_CePfeMIBNotifications_ObjectIdentity = ObjectIdentity
cePfeMIBNotifications = _CePfeMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 0)
)
_CePfeMIBObjects_ObjectIdentity = ObjectIdentity
cePfeMIBObjects = _CePfeMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1)
)
_CePfePerformance_ObjectIdentity = ObjectIdentity
cePfePerformance = _CePfePerformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1)
)
_CePfePerfConfigTable_Object = MibTable
cePfePerfConfigTable = _CePfePerfConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cePfePerfConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfConfigTable.setDescription("This table contains configuration information on a PFE pipeline.")
_CePfePerfConfigEntry_Object = MibTableRow
cePfePerfConfigEntry = _CePfePerfConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 1, 1)
)
cePfePerfConfigEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cePfePerfConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfConfigEntry.setDescription("An entry will exist for each entry in the entPhysicalTable that correspond to an active PFE pipeline.")


class _CePfePerfConfigTimeElapsed_Type(Unsigned32):
    """Custom type cePfePerfConfigTimeElapsed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_CePfePerfConfigTimeElapsed_Type.__name__ = "Unsigned32"
_CePfePerfConfigTimeElapsed_Object = MibTableColumn
cePfePerfConfigTimeElapsed = _CePfePerfConfigTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 1, 1, 1),
    _CePfePerfConfigTimeElapsed_Type()
)
cePfePerfConfigTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfConfigTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfConfigTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    cePfePerfConfigTimeElapsed.setDescription("The number of seconds that have elapsed since the beginning of the current 15 min interval. If for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _CePfePerfConfigValidIntervals_Type(Unsigned32):
    """Custom type cePfePerfConfigValidIntervals based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CePfePerfConfigValidIntervals_Type.__name__ = "Unsigned32"
_CePfePerfConfigValidIntervals_Object = MibTableColumn
cePfePerfConfigValidIntervals = _CePfePerfConfigValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 1, 1, 2),
    _CePfePerfConfigValidIntervals_Type()
)
cePfePerfConfigValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfConfigValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfConfigValidIntervals.setDescription("The number of completed 15 min intervals for which valid PFE performance data has been collected. The value will be 96 unless the interface was brought online within the last 24 hours, in which case the value will be the number of completed 15 minute intervals since the PFE pipeline has been online.")


class _CePfePerfConfigThldUtilization_Type(Percentage):
    """Custom type cePfePerfConfigThldUtilization based on Percentage"""
    defaultValue = 0


_CePfePerfConfigThldUtilization_Type.__name__ = "Percentage"
_CePfePerfConfigThldUtilization_Object = MibTableColumn
cePfePerfConfigThldUtilization = _CePfePerfConfigThldUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 1, 1, 3),
    _CePfePerfConfigThldUtilization_Type()
)
cePfePerfConfigThldUtilization.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cePfePerfConfigThldUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfConfigThldUtilization.setDescription("This object contains the threshold value for the cePfePerfCurrentUtilization object. If during the last 5 second measurement period the cePfePerfCurrentUtilization object becomes greater than or equal to this threshold value, an event of type 'thldUtilizationEvent' will be genera- ted. Value of zero indicates that no comparison is being made between the cePfePerfCurrentUtilization object value and the threshold value, therefore no event action will be gene- rated.")


class _CePfePerfConfigThldEfficiency_Type(Percentage):
    """Custom type cePfePerfConfigThldEfficiency based on Percentage"""
    defaultValue = 0


_CePfePerfConfigThldEfficiency_Type.__name__ = "Percentage"
_CePfePerfConfigThldEfficiency_Object = MibTableColumn
cePfePerfConfigThldEfficiency = _CePfePerfConfigThldEfficiency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 1, 1, 4),
    _CePfePerfConfigThldEfficiency_Type()
)
cePfePerfConfigThldEfficiency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cePfePerfConfigThldEfficiency.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfConfigThldEfficiency.setDescription("This object contains the threshold value for the cePfePerfCurrentEffciency object. If during the last 5 second measurement period the cePfePerfCurrentEfficiency object becomes less than or equal to this threshold value, an event of type 'thldEfficiencyEvent' will be genera- ted. Value of zero indicates that no comparison is being made between the cePfePerfCurrentEfficiency object value and the threshold value, therefore no event action will be gene- rated.")


class _CePfePerfConfigThld1MinUtilization_Type(Percentage):
    """Custom type cePfePerfConfigThld1MinUtilization based on Percentage"""
    defaultValue = 0


_CePfePerfConfigThld1MinUtilization_Type.__name__ = "Percentage"
_CePfePerfConfigThld1MinUtilization_Object = MibTableColumn
cePfePerfConfigThld1MinUtilization = _CePfePerfConfigThld1MinUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 1, 1, 5),
    _CePfePerfConfigThld1MinUtilization_Type()
)
cePfePerfConfigThld1MinUtilization.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cePfePerfConfigThld1MinUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfConfigThld1MinUtilization.setDescription("This object contains the threshold value for the cePfePerfCurrent1MinUtilization object. If during the last 1 minute measurement period the cePfePerfCurrent1MinUtilization object becomes greater than or equal to this threshold value, an event of type 'thld1MinUtilizationEvent' will be genera- ted. Value of zero indicates that no comparison is being made between the cePfePerfCurrent1MinUtilization object value and the threshold value, therefore no event action will be gene- rated.")


class _CePfePerfConfigThld1MinEfficiency_Type(Percentage):
    """Custom type cePfePerfConfigThld1MinEfficiency based on Percentage"""
    defaultValue = 0


_CePfePerfConfigThld1MinEfficiency_Type.__name__ = "Percentage"
_CePfePerfConfigThld1MinEfficiency_Object = MibTableColumn
cePfePerfConfigThld1MinEfficiency = _CePfePerfConfigThld1MinEfficiency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 1, 1, 6),
    _CePfePerfConfigThld1MinEfficiency_Type()
)
cePfePerfConfigThld1MinEfficiency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cePfePerfConfigThld1MinEfficiency.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfConfigThld1MinEfficiency.setDescription("This object contains the threshold value for the cePfePerfCurrent1MinEfficiency object. If during the last 1 minute measurement period the cePfePerfCurrent1MinEfficiency object becomes less than or equal to this threshold value, an event of type 'thld1MinEfficiencyEvent' will be genera- ted. Value of zero indicates that no comparison is being made between the cePfePerfCurrent1MinEfficiency object value and the threshold value, therefore no event action will be gene- rated.")


class _CePfePerfConfigThld5MinUtilization_Type(Percentage):
    """Custom type cePfePerfConfigThld5MinUtilization based on Percentage"""
    defaultValue = 0


_CePfePerfConfigThld5MinUtilization_Type.__name__ = "Percentage"
_CePfePerfConfigThld5MinUtilization_Object = MibTableColumn
cePfePerfConfigThld5MinUtilization = _CePfePerfConfigThld5MinUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 1, 1, 7),
    _CePfePerfConfigThld5MinUtilization_Type()
)
cePfePerfConfigThld5MinUtilization.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cePfePerfConfigThld5MinUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfConfigThld5MinUtilization.setDescription("This object contains the threshold value for the cePfePerfCurrent5MinUtilization object. If during the last 5 minute measurement period the cePfePerfCurrent5MinUtilization object becomes greater than or equal to this threshold value, an event of type 'thld5MinUtilizationEvent' will be genera- ted. Value of zero indicates that no comparison is being made between the cePfePerfCurrent5MinUtilization object value and the threshold value, therefore no event action will be gene- rated.")


class _CePfePerfConfigThld5MinEfficiency_Type(Percentage):
    """Custom type cePfePerfConfigThld5MinEfficiency based on Percentage"""
    defaultValue = 0


_CePfePerfConfigThld5MinEfficiency_Type.__name__ = "Percentage"
_CePfePerfConfigThld5MinEfficiency_Object = MibTableColumn
cePfePerfConfigThld5MinEfficiency = _CePfePerfConfigThld5MinEfficiency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 1, 1, 8),
    _CePfePerfConfigThld5MinEfficiency_Type()
)
cePfePerfConfigThld5MinEfficiency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cePfePerfConfigThld5MinEfficiency.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfConfigThld5MinEfficiency.setDescription("This object contains the threshold value for the cePfePerfCurrent5MinEfficiency object. If during the last 5 minute measurement period the cePfePerfCurrent5MinEfficiency object becomes less than or equal to this threshold value, an event of type 'thld5MinEfficiencyEvent' will be genera- ted. Value of zero indicates that no comparison is being made between the cePfePerfCurrent5MinEfficiency object value and the threshold value, therefore no event action will be gene- rated.")
_CePfePerfCurrentTable_Object = MibTable
cePfePerfCurrentTable = _CePfePerfCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cePfePerfCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfCurrentTable.setDescription("This table maintains PFE current running performance, which are collected at various measurement periods.")
_CePfePerfCurrentEntry_Object = MibTableRow
cePfePerfCurrentEntry = _CePfePerfCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cePfePerfCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfCurrentEntry.setDescription("An entry containing performance information applicable to a particular PFE pipeline.")
_CePfePerfCurrentUtilization_Type = CurrentUtilization
_CePfePerfCurrentUtilization_Object = MibTableColumn
cePfePerfCurrentUtilization = _CePfePerfCurrentUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 2, 1, 1),
    _CePfePerfCurrentUtilization_Type()
)
cePfePerfCurrentUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfCurrentUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfCurrentUtilization.setDescription("This object provides the actual PFE percentage utilization. It is determined by the number of new work contexts + feedback contexts divided by total number of contexts that can be supported by the PFE pipeline.")
_CePfePerfCurrentEfficiency_Type = CurrentEfficiency
_CePfePerfCurrentEfficiency_Object = MibTableColumn
cePfePerfCurrentEfficiency = _CePfePerfCurrentEfficiency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 2, 1, 2),
    _CePfePerfCurrentEfficiency_Type()
)
cePfePerfCurrentEfficiency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfCurrentEfficiency.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfCurrentEfficiency.setDescription("This object provides the actual PFE percentage efficiency. It is determined by the total number of contexts per second divided by maximum theoretical contexts per second supported by the PFE pipeline. Under normal conditions, this number will be 100 and when efficiency starts degrading, it will start going down until it reaches zero.")
_CePfePerfCurrent1MinUtilization_Type = CurrentUtilization
_CePfePerfCurrent1MinUtilization_Object = MibTableColumn
cePfePerfCurrent1MinUtilization = _CePfePerfCurrent1MinUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 2, 1, 3),
    _CePfePerfCurrent1MinUtilization_Type()
)
cePfePerfCurrent1MinUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfCurrent1MinUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfCurrent1MinUtilization.setDescription("This object provides the PFE percentage utilization over the previous 1 minute period. It is determined by the number of new work contexts + feedback contexts divided by total number of contexts that can be supported by the PFE pipeline.")
_CePfePerfCurrent1MinEfficiency_Type = CurrentEfficiency
_CePfePerfCurrent1MinEfficiency_Object = MibTableColumn
cePfePerfCurrent1MinEfficiency = _CePfePerfCurrent1MinEfficiency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 2, 1, 4),
    _CePfePerfCurrent1MinEfficiency_Type()
)
cePfePerfCurrent1MinEfficiency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfCurrent1MinEfficiency.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfCurrent1MinEfficiency.setDescription("This object provides the PFE percentage efficiency over the previous 1 minute period. It is determined by the totalnumber of contexts per second divided by maximum theoretical contexts per second supported by the PFE pipeline. Under normal conditions, this number will be 100 and when efficiency starts degrading, it will start going down until it reaches zero.")
_CePfePerfCurrent5MinUtilization_Type = CurrentUtilization
_CePfePerfCurrent5MinUtilization_Object = MibTableColumn
cePfePerfCurrent5MinUtilization = _CePfePerfCurrent5MinUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 2, 1, 5),
    _CePfePerfCurrent5MinUtilization_Type()
)
cePfePerfCurrent5MinUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfCurrent5MinUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfCurrent5MinUtilization.setDescription("This object provides the PFE percentage utilization over the previous 5 minutes period. It is determined by the number of new work contexts + feedback contexts divided by total number of contexts that can be supported by the PFE pipeline.")
_CePfePerfCurrent5MinEfficiency_Type = CurrentEfficiency
_CePfePerfCurrent5MinEfficiency_Object = MibTableColumn
cePfePerfCurrent5MinEfficiency = _CePfePerfCurrent5MinEfficiency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 2, 1, 6),
    _CePfePerfCurrent5MinEfficiency_Type()
)
cePfePerfCurrent5MinEfficiency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfCurrent5MinEfficiency.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfCurrent5MinEfficiency.setDescription("This object provides the PFE percentage efficiency over the previous 5 minutes period. It is determined by the total number of contexts per second divided by maximum theoretical contexts per second supported by the PFE pipeline. Under normal conditions, this number will be 100 and when efficiency starts degrading, it will start going down until it reaches zero.")
_CePfePerfIntervalTable_Object = MibTable
cePfePerfIntervalTable = _CePfePerfIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cePfePerfIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfIntervalTable.setDescription("This table contains performance statistics for completed 15 minutes intervals, specifically up to 96 such intervals over a 24 hours of operation.")
_CePfePerfIntervalEntry_Object = MibTableRow
cePfePerfIntervalEntry = _CePfePerfIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 3, 1)
)
cePfePerfIntervalEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-PFE-MIB", "cePfePerfIntervalNumber"),
)
if mibBuilder.loadTexts:
    cePfePerfIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfIntervalEntry.setDescription("An entry containing performance information applicable to a particular PFE pipeline at a specific interval.")


class _CePfePerfIntervalNumber_Type(Unsigned32):
    """Custom type cePfePerfIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CePfePerfIntervalNumber_Type.__name__ = "Unsigned32"
_CePfePerfIntervalNumber_Object = MibTableColumn
cePfePerfIntervalNumber = _CePfePerfIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 3, 1, 1),
    _CePfePerfIntervalNumber_Type()
)
cePfePerfIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cePfePerfIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfIntervalNumber.setDescription("An interval number between 1 and 96, where 1 is the most recently completed 15 min interval and 96 is the 15 min interval completed 23 hours and 45 minutes prior to interval 1.")
_CePfePerfIntervalUtilization_Type = IntervalUtilization
_CePfePerfIntervalUtilization_Object = MibTableColumn
cePfePerfIntervalUtilization = _CePfePerfIntervalUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 3, 1, 2),
    _CePfePerfIntervalUtilization_Type()
)
cePfePerfIntervalUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfIntervalUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfIntervalUtilization.setDescription("The percentage of processor utilization by the PFE pipeline during this completed 15 min interval.")
_CePfePerfIntervalEfficiency_Type = IntervalEfficiency
_CePfePerfIntervalEfficiency_Object = MibTableColumn
cePfePerfIntervalEfficiency = _CePfePerfIntervalEfficiency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 3, 1, 3),
    _CePfePerfIntervalEfficiency_Type()
)
cePfePerfIntervalEfficiency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfIntervalEfficiency.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfIntervalEfficiency.setDescription("The percentage of processor efficiency by the PFE pipeline during this completed 15 min interval. Under normal conditions, this number will be 100 and when efficiency starts degrading, it will start going down until it reaches zero.")
_CePfePerfTotalTable_Object = MibTable
cePfePerfTotalTable = _CePfePerfTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cePfePerfTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfTotalTable.setDescription("This table contains the running utilization and efficiency of the PFE pipeline for the 24 hour period preceding the current interval. If the agent was restarted less than 24 hours ago, i.e., when there are less than 96 intervals in the cePfePerfIntervalTable, it will contain the running utiliza- tion and efficiency up to the last collected 15 minute inter- val.")
_CePfePerfTotalEntry_Object = MibTableRow
cePfePerfTotalEntry = _CePfePerfTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 4, 1)
)
cePfePerfTotalEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cePfePerfTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfTotalEntry.setDescription("An entry containing performance information applicable to a particular PFE pipeline at the end of each interval in the cePfePerfIntervalTable.")
_CePfePerfTotalUtilization_Type = TotalUtilization
_CePfePerfTotalUtilization_Object = MibTableColumn
cePfePerfTotalUtilization = _CePfePerfTotalUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 4, 1, 1),
    _CePfePerfTotalUtilization_Type()
)
cePfePerfTotalUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfTotalUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfTotalUtilization.setDescription("The running utilization by the PFE pipeline for the prece- ding 24 hrs.")
_CePfePerfTotalEfficiency_Type = TotalEfficiency
_CePfePerfTotalEfficiency_Object = MibTableColumn
cePfePerfTotalEfficiency = _CePfePerfTotalEfficiency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 1, 4, 1, 2),
    _CePfePerfTotalEfficiency_Type()
)
cePfePerfTotalEfficiency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfePerfTotalEfficiency.setStatus("current")
if mibBuilder.loadTexts:
    cePfePerfTotalEfficiency.setDescription("The running efficiency by the PFE pipeline for the preceding 24 hrs. Under normal conditions, this number will be 100 and when efficiency starts degrading, it will start going down until it reaches zero.")
_CePfeHistory_ObjectIdentity = ObjectIdentity
cePfeHistory = _CePfeHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2)
)


class _CePfeHistNotifiesEnable_Type(EventType):
    """Custom type cePfeHistNotifiesEnable based on EventType"""
    defaultValue = 1


_CePfeHistNotifiesEnable_Type.__name__ = "EventType"
_CePfeHistNotifiesEnable_Object = MibScalar
cePfeHistNotifiesEnable = _CePfeHistNotifiesEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 1),
    _CePfeHistNotifiesEnable_Type()
)
cePfeHistNotifiesEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cePfeHistNotifiesEnable.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistNotifiesEnable.setDescription("This object indicates what type of action should be taken by the agent when a event is generated.")


class _CePfeHistTableSize_Type(Unsigned32):
    """Custom type cePfeHistTableSize based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CePfeHistTableSize_Type.__name__ = "Unsigned32"
_CePfeHistTableSize_Object = MibScalar
cePfeHistTableSize = _CePfeHistTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 2),
    _CePfeHistTableSize_Type()
)
cePfeHistTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cePfeHistTableSize.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistTableSize.setDescription("This object specifies the number of entries that the cePfeHistTable can contain. When a event is generated, and the capacity of the cePfeHistTable has reached the value specified by this object, then the agent deletes the oldest entity in order to accommodate the new entry. A value of '0' prevents any history from being retained.")


class _CePfeHistTableLastIndex_Type(Unsigned32):
    """Custom type cePfeHistTableLastIndex based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CePfeHistTableLastIndex_Type.__name__ = "Unsigned32"
_CePfeHistTableLastIndex_Object = MibScalar
cePfeHistTableLastIndex = _CePfeHistTableLastIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 3),
    _CePfeHistTableLastIndex_Type()
)
cePfeHistTableLastIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfeHistTableLastIndex.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistTableLastIndex.setDescription("This object specifies the value of the cePfeHistIndex object corresponding to the last entry added to the table by the agent. It will return zero if there are no entries in the table. If the management client uses the notifications defined by this module, then it can poll this object to determine whether it has missed a notification sent by the agent.")
_CePfeHistTable_Object = MibTable
cePfeHistTable = _CePfeHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cePfeHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistTable.setDescription("This table contains a history of events generated by the agent.")
_CePfeHistEntry_Object = MibTableRow
cePfeHistEntry = _CePfeHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 4, 1)
)
cePfeHistEntry.setIndexNames(
    (0, "CISCO-ENTITY-PFE-MIB", "cePfeHistIndex"),
)
if mibBuilder.loadTexts:
    cePfeHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistEntry.setDescription("An entry will exist for each event that has occured while cePfeHistNotifiesEnable object is set to 'log(2)' or 'logAndNotify(4)'.")


class _CePfeHistIndex_Type(Unsigned32):
    """Custom type cePfeHistIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CePfeHistIndex_Type.__name__ = "Unsigned32"
_CePfeHistIndex_Object = MibTableColumn
cePfeHistIndex = _CePfeHistIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 4, 1, 1),
    _CePfeHistIndex_Type()
)
cePfeHistIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cePfeHistIndex.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistIndex.setDescription("An integer value uniquely identifying the entry in the table. The value of this object starts at '1' and monotonically increases for each event condition transition monitored by the agent. If the value of this object is '4294967295', the agent will reset the index to '1' upon monitoring the next event condition transition.")
_CePfeHistEntPhysIndex_Type = PhysicalIndex
_CePfeHistEntPhysIndex_Object = MibTableColumn
cePfeHistEntPhysIndex = _CePfeHistEntPhysIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 4, 1, 2),
    _CePfeHistEntPhysIndex_Type()
)
cePfeHistEntPhysIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfeHistEntPhysIndex.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistEntPhysIndex.setDescription("The value in this object is equal to the value of the entPhysicalIndex, from the Physical Entity Table (RFC 2037), that is associated with the PFE pipeline that has caused this event.")
_CePfeHistType_Type = HistEventType
_CePfeHistType_Object = MibTableColumn
cePfeHistType = _CePfeHistType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 4, 1, 3),
    _CePfeHistType_Type()
)
cePfeHistType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfeHistType.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistType.setDescription("This object describes the type of event that has occurred.")
_CePfeHistThld_Type = Percentage
_CePfeHistThld_Object = MibTableColumn
cePfeHistThld = _CePfeHistThld_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 4, 1, 4),
    _CePfeHistThld_Type()
)
cePfeHistThld.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfeHistThld.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistThld.setDescription("The configured value of the specific threshold.")
_CePfeHistValue_Type = Percentage
_CePfeHistValue_Object = MibTableColumn
cePfeHistValue = _CePfeHistValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 4, 1, 5),
    _CePfeHistValue_Type()
)
cePfeHistValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfeHistValue.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistValue.setDescription("The actual value of the specific performance objects, at the time of the sample, which is related to the threshold event.")
_CePfeHistRestartReason_Type = DisplayString
_CePfeHistRestartReason_Object = MibTableColumn
cePfeHistRestartReason = _CePfeHistRestartReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 4, 1, 6),
    _CePfeHistRestartReason_Type()
)
cePfeHistRestartReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfeHistRestartReason.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistRestartReason.setDescription("The reason for which the PFE pipeline has restarted.")
_CePfeHistTimeStamp_Type = TimeStamp
_CePfeHistTimeStamp_Object = MibTableColumn
cePfeHistTimeStamp = _CePfeHistTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 1, 2, 4, 1, 7),
    _CePfeHistTimeStamp_Type()
)
cePfeHistTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cePfeHistTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cePfeHistTimeStamp.setDescription("This object specifies the value of the sysUpTime object at the time the event was generated.")
_CePfeMIBConformance_ObjectIdentity = ObjectIdentity
cePfeMIBConformance = _CePfeMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 2)
)
_CePfeMIBCompliances_ObjectIdentity = ObjectIdentity
cePfeMIBCompliances = _CePfeMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 2, 1)
)
_CePfeMIBGroups_ObjectIdentity = ObjectIdentity
cePfeMIBGroups = _CePfeMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 2, 2)
)
cePfePerfConfigEntry.registerAugmentions(
    ("CISCO-ENTITY-PFE-MIB",
     "cePfePerfCurrentEntry")
)
cePfePerfCurrentEntry.setIndexNames(*cePfePerfConfigEntry.getIndexNames())

# Managed Objects groups

cePfeMIBPerformanceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 2, 2, 1)
)
cePfeMIBPerformanceGroup.setObjects(
      *(("CISCO-ENTITY-PFE-MIB", "cePfeHistTableSize"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistTableLastIndex"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistNotifiesEnable"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfConfigTimeElapsed"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfConfigValidIntervals"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfConfigThldUtilization"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfConfigThldEfficiency"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfConfigThld1MinUtilization"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfConfigThld1MinEfficiency"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfConfigThld5MinUtilization"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfConfigThld5MinEfficiency"))
)
if mibBuilder.loadTexts:
    cePfeMIBPerformanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cePfeMIBPerformanceGroup.setDescription("The collection of objects which are used to manage the per- formance history of the PFE pipeline.")

cePfeMIBCurrentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 2, 2, 2)
)
cePfeMIBCurrentGroup.setObjects(
      *(("CISCO-ENTITY-PFE-MIB", "cePfePerfCurrentUtilization"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfCurrentEfficiency"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfCurrent1MinUtilization"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfCurrent1MinEfficiency"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfCurrent5MinUtilization"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfCurrent5MinEfficiency"))
)
if mibBuilder.loadTexts:
    cePfeMIBCurrentGroup.setStatus("current")
if mibBuilder.loadTexts:
    cePfeMIBCurrentGroup.setDescription("The collection of objects which are used to maintain the PFE processor's performance history over a 24 hour of operation.")

cePfeMIBIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 2, 2, 3)
)
cePfeMIBIntervalGroup.setObjects(
      *(("CISCO-ENTITY-PFE-MIB", "cePfePerfIntervalUtilization"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfIntervalEfficiency"))
)
if mibBuilder.loadTexts:
    cePfeMIBIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cePfeMIBIntervalGroup.setDescription("The collection of objects which are used to maintain the PFE processor's performance history over a 24 hour of operation.")

cePfeMIBTotalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 2, 2, 4)
)
cePfeMIBTotalGroup.setObjects(
      *(("CISCO-ENTITY-PFE-MIB", "cePfePerfTotalUtilization"),
        ("CISCO-ENTITY-PFE-MIB", "cePfePerfTotalEfficiency"))
)
if mibBuilder.loadTexts:
    cePfeMIBTotalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cePfeMIBTotalGroup.setDescription("The collection of objects which are used to manage the threshold configuration for the PFE pipeline performance.")

cePfeMIBHistGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 2, 2, 5)
)
cePfeMIBHistGroup.setObjects(
      *(("CISCO-ENTITY-PFE-MIB", "cePfeHistEntPhysIndex"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistType"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistThld"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistValue"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistRestartReason"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistTimeStamp"))
)
if mibBuilder.loadTexts:
    cePfeMIBHistGroup.setStatus("current")
if mibBuilder.loadTexts:
    cePfeMIBHistGroup.setDescription("The collection of objects which are used to manage the threshold configuration for the PFE pipeline performance.")


# Notification objects

cePfeHistThldEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 0, 1)
)
cePfeHistThldEvent.setObjects(
      *(("CISCO-ENTITY-PFE-MIB", "cePfeHistEntPhysIndex"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistType"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistThld"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistValue"))
)
if mibBuilder.loadTexts:
    cePfeHistThldEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cePfeHistThldEvent.setDescription("This notification is generated when a threshold event has occurred and the cePfeHistNotifiesEnable is set to 'notify (3)' or 'logAndNotify(4)'. After generating this notification, another such notifica- tion will not be sent out until the sample value has fallen below the threshold value.")

cePfeHistRestartEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 0, 2)
)
cePfeHistRestartEvent.setObjects(
      *(("CISCO-ENTITY-PFE-MIB", "cePfeHistEntPhysIndex"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistRestartReason"))
)
if mibBuilder.loadTexts:
    cePfeHistRestartEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cePfeHistRestartEvent.setDescription("This notification is generated when a restart event has occurred and the cePfeHistNotifiesEnable is set to 'notifyp (3)' or 'logAndNotify(4)'.")


# Notifications groups

cePfeMIBHistEventGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 2, 2, 6)
)
cePfeMIBHistEventGroup.setObjects(
      *(("CISCO-ENTITY-PFE-MIB", "cePfeHistThldEvent"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeHistRestartEvent"))
)
if mibBuilder.loadTexts:
    cePfeMIBHistEventGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cePfeMIBHistEventGroup.setDescription("The collection of objects which are used to generate a threshold event for the PFE pipeline performance.")


# Agent capabilities


# Module compliance

cePfeMIBPerformanceCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 265, 2, 1, 1)
)
cePfeMIBPerformanceCompliance.setObjects(
      *(("CISCO-ENTITY-PFE-MIB", "cePfeMIBPerformanceGroup"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeMIBCurrentGroup"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeMIBHistGroup"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeMIBHistEventGroup"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeMIBIntervalGroup"),
        ("CISCO-ENTITY-PFE-MIB", "cePfeMIBTotalGroup"))
)
if mibBuilder.loadTexts:
    cePfeMIBPerformanceCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cePfeMIBPerformanceCompliance.setDescription("An Entity-MIB implementation can implement this module to provide PFE pipeline performance history.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-PFE-MIB",
    **{"CurrentUtilization": CurrentUtilization,
       "CurrentEfficiency": CurrentEfficiency,
       "IntervalUtilization": IntervalUtilization,
       "IntervalEfficiency": IntervalEfficiency,
       "TotalUtilization": TotalUtilization,
       "TotalEfficiency": TotalEfficiency,
       "Percentage": Percentage,
       "EventType": EventType,
       "HistEventType": HistEventType,
       "ciscoEntityPfeMib": ciscoEntityPfeMib,
       "cePfeMIBNotifications": cePfeMIBNotifications,
       "cePfeHistThldEvent": cePfeHistThldEvent,
       "cePfeHistRestartEvent": cePfeHistRestartEvent,
       "cePfeMIBObjects": cePfeMIBObjects,
       "cePfePerformance": cePfePerformance,
       "cePfePerfConfigTable": cePfePerfConfigTable,
       "cePfePerfConfigEntry": cePfePerfConfigEntry,
       "cePfePerfConfigTimeElapsed": cePfePerfConfigTimeElapsed,
       "cePfePerfConfigValidIntervals": cePfePerfConfigValidIntervals,
       "cePfePerfConfigThldUtilization": cePfePerfConfigThldUtilization,
       "cePfePerfConfigThldEfficiency": cePfePerfConfigThldEfficiency,
       "cePfePerfConfigThld1MinUtilization": cePfePerfConfigThld1MinUtilization,
       "cePfePerfConfigThld1MinEfficiency": cePfePerfConfigThld1MinEfficiency,
       "cePfePerfConfigThld5MinUtilization": cePfePerfConfigThld5MinUtilization,
       "cePfePerfConfigThld5MinEfficiency": cePfePerfConfigThld5MinEfficiency,
       "cePfePerfCurrentTable": cePfePerfCurrentTable,
       "cePfePerfCurrentEntry": cePfePerfCurrentEntry,
       "cePfePerfCurrentUtilization": cePfePerfCurrentUtilization,
       "cePfePerfCurrentEfficiency": cePfePerfCurrentEfficiency,
       "cePfePerfCurrent1MinUtilization": cePfePerfCurrent1MinUtilization,
       "cePfePerfCurrent1MinEfficiency": cePfePerfCurrent1MinEfficiency,
       "cePfePerfCurrent5MinUtilization": cePfePerfCurrent5MinUtilization,
       "cePfePerfCurrent5MinEfficiency": cePfePerfCurrent5MinEfficiency,
       "cePfePerfIntervalTable": cePfePerfIntervalTable,
       "cePfePerfIntervalEntry": cePfePerfIntervalEntry,
       "cePfePerfIntervalNumber": cePfePerfIntervalNumber,
       "cePfePerfIntervalUtilization": cePfePerfIntervalUtilization,
       "cePfePerfIntervalEfficiency": cePfePerfIntervalEfficiency,
       "cePfePerfTotalTable": cePfePerfTotalTable,
       "cePfePerfTotalEntry": cePfePerfTotalEntry,
       "cePfePerfTotalUtilization": cePfePerfTotalUtilization,
       "cePfePerfTotalEfficiency": cePfePerfTotalEfficiency,
       "cePfeHistory": cePfeHistory,
       "cePfeHistNotifiesEnable": cePfeHistNotifiesEnable,
       "cePfeHistTableSize": cePfeHistTableSize,
       "cePfeHistTableLastIndex": cePfeHistTableLastIndex,
       "cePfeHistTable": cePfeHistTable,
       "cePfeHistEntry": cePfeHistEntry,
       "cePfeHistIndex": cePfeHistIndex,
       "cePfeHistEntPhysIndex": cePfeHistEntPhysIndex,
       "cePfeHistType": cePfeHistType,
       "cePfeHistThld": cePfeHistThld,
       "cePfeHistValue": cePfeHistValue,
       "cePfeHistRestartReason": cePfeHistRestartReason,
       "cePfeHistTimeStamp": cePfeHistTimeStamp,
       "cePfeMIBConformance": cePfeMIBConformance,
       "cePfeMIBCompliances": cePfeMIBCompliances,
       "cePfeMIBPerformanceCompliance": cePfeMIBPerformanceCompliance,
       "cePfeMIBGroups": cePfeMIBGroups,
       "cePfeMIBPerformanceGroup": cePfeMIBPerformanceGroup,
       "cePfeMIBCurrentGroup": cePfeMIBCurrentGroup,
       "cePfeMIBIntervalGroup": cePfeMIBIntervalGroup,
       "cePfeMIBTotalGroup": cePfeMIBTotalGroup,
       "cePfeMIBHistGroup": cePfeMIBHistGroup,
       "cePfeMIBHistEventGroup": cePfeMIBHistEventGroup}
)
