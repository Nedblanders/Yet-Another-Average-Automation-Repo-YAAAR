# SNMP MIB module (CISCO-WAN-NCDP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-NCDP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:01 2026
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

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoWanNcdpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223)
)
if mibBuilder.loadTexts:
    ciscoWanNcdpMIB.setRevisions(
        ("2001-11-07 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanNcdpMIB.setLastUpdated("200111070000Z")
if mibBuilder.loadTexts:
    ciscoWanNcdpMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoWanNcdpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-atm@ciscoWAN.com")
if mibBuilder.loadTexts:
    ciscoWanNcdpMIB.setDescription("This MIB module is intended for the management of network clock distribution and the Network Clock Distribution Protocol (NCDP) in Cisco MGX ATM switches. This MIB allows enabling automatic network clock configuration and distribution as well as configuration of manual clock sources. NCDP allows automatic distribution of network clocking sources in the network. A spanning network clock distribution tree is constructed by each node in the network and each node is synchonized to one single 'master' clock reference. A source of network clock for the device may be an oscillator local to the device or a Building Integrated Timing Supply (BITS) port or an interface that supports synchronous clock recovery. An 'index'('cwnClockSourceIndex') is assigned by the NCDP protocol entity in the managed system to identify each available source of network clock on the managed system.")


# Types definitions


# TEXTUAL-CONVENTIONS



class ClockStratum(TextualConvention, Integer32):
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("s1", 2),
          ("s2e", 3),
          ("s2", 4),
          ("s3e", 5),
          ("s3", 6),
          ("s4e", 7),
          ("s4", 8))
    )

    if mibBuilder.loadTexts:
        description = "The stratum level associated with a source of network clock or a device."
    if mibBuilder.loadTexts:
        reference = "American National Standards Institute, ANSI T1.101, 'Synchronization Interface for Digital Networks'. Bell Communications Research, GR-436-CORE, 'Digital Network Synchronization Plan'."


class ClockHealthStatus(TextualConvention, Integer32):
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
        *(("good", 1),
          ("bad", 2),
          ("unknown", 3))
    )

    if mibBuilder.loadTexts:
        description = "The health of a source of network clock. A value of 'good' indicates that a given source of network clock is known by the managed system to be good. This indicates the managed system was able to 'lock' onto the clock source. A value of 'bad' indicates that a given source of network clock is known by the managed system to be bad. This indicates the managed system was not able to 'lock' onto the clock source. A value of 'unknown' indicates that the health of the source of network clock is unknown to the managed system. This indicates the managed system has not tried to 'lock' onto the clock source."


class ClockSourceIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "An 'index' assigned by the device that uniquely identifies an available clock source on the device."


# MIB Managed Objects in the order of their OIDs

_CwnMIBObjects_ObjectIdentity = ObjectIdentity
cwnMIBObjects = _CwnMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1)
)
_CwnGlobal_ObjectIdentity = ObjectIdentity
cwnGlobal = _CwnGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 1)
)


class _CwnDistributionMethod_Type(Integer32):
    """Custom type cwnDistributionMethod based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ncdp", 1),
          ("manual", 2))
    )


_CwnDistributionMethod_Type.__name__ = "Integer32"
_CwnDistributionMethod_Object = MibScalar
cwnDistributionMethod = _CwnDistributionMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 1, 1),
    _CwnDistributionMethod_Type()
)
cwnDistributionMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwnDistributionMethod.setStatus("current")
if mibBuilder.loadTexts:
    cwnDistributionMethod.setDescription("The method used to distribute network clock for the device. When the mode of operation is 'ncdp', this device participates in NCDP protocol. A single 'master' clock source will be identified as the clock source for this network as a result. The tables 'cwnAtmSourceTable' and 'cwnAtmInterfaceTable' are used in this mode. When the mode of operation is 'manual', the network clock source is statically configured in this device. The table 'cwnManualSourceTable' is used in this mode.")


class _CwnNodeStratum_Type(ClockStratum):
    """Custom type cwnNodeStratum based on ClockStratum"""
    defaultValue = 4


_CwnNodeStratum_Type.__name__ = "ClockStratum"
_CwnNodeStratum_Object = MibScalar
cwnNodeStratum = _CwnNodeStratum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 1, 2),
    _CwnNodeStratum_Type()
)
cwnNodeStratum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwnNodeStratum.setStatus("current")
if mibBuilder.loadTexts:
    cwnNodeStratum.setDescription("This variable contains the stratum level of the node. This object is only used if the distribution method is 'ncdp'.")


class _CwnMaxDiameter_Type(Integer32):
    """Custom type cwnMaxDiameter based on Integer32"""
    defaultValue = 20

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3, 255),
    )


_CwnMaxDiameter_Type.__name__ = "Integer32"
_CwnMaxDiameter_Object = MibScalar
cwnMaxDiameter = _CwnMaxDiameter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 1, 3),
    _CwnMaxDiameter_Type()
)
cwnMaxDiameter.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwnMaxDiameter.setStatus("current")
if mibBuilder.loadTexts:
    cwnMaxDiameter.setDescription("The maximum possible height of a network clock distribution tree in the network. This variable must be configured with the same value for all devices participating in NCDP within the network. This object is only used if the distribution method is 'ncdp'.")


class _CwnMessageInterval_Type(Integer32):
    """Custom type cwnMessageInterval based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(75, 60000),
    )


_CwnMessageInterval_Type.__name__ = "Integer32"
_CwnMessageInterval_Object = MibScalar
cwnMessageInterval = _CwnMessageInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 1, 4),
    _CwnMessageInterval_Type()
)
cwnMessageInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwnMessageInterval.setStatus("current")
if mibBuilder.loadTexts:
    cwnMessageInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cwnMessageInterval.setDescription("The interval at which NCDP configuration PDUs ('Hellos') are to be generated. The message interval directly affects the convergence time of the NCDP algorithm. Convergence time is equal to the max network diameter * message interval + transmission delays + the time a configuration PDU is spent being processed in each device. Thus if transmission delays and processing delays are both close to 0, the convergence time is approximately ( max network diameter * message interval ) milliseconds. This object is only used if the distribution method is 'ncdp'.")


class _CwnHoldTime_Type(Integer32):
    """Custom type cwnHoldTime based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(75, 60000),
    )


_CwnHoldTime_Type.__name__ = "Integer32"
_CwnHoldTime_Object = MibScalar
cwnHoldTime = _CwnHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 1, 5),
    _CwnHoldTime_Type()
)
cwnHoldTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwnHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cwnHoldTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cwnHoldTime.setDescription("The minimum delay between the transmission of two consecutive NCDP configuration PDUs on an interface. The value of this object should normally be set to match the value of cwnMessageInterval. If the value of this object is higher than the value of cwnMessageInterval, NCDP configuration PDUs will end up being propagated at the rate specified by the value of this object instead. This object is only used if the distribution method is 'ncdp'.")


class _CwnChangeReason_Type(Integer32):
    """Custom type cwnChangeReason based on Integer32"""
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
        *(("other", 1),
          ("none", 2),
          ("lossOfLock", 3),
          ("lossOfActivity", 4),
          ("ncdpRestructure", 5))
    )


_CwnChangeReason_Type.__name__ = "Integer32"
_CwnChangeReason_Object = MibScalar
cwnChangeReason = _CwnChangeReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 1, 6),
    _CwnChangeReason_Type()
)
cwnChangeReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwnChangeReason.setStatus("current")
if mibBuilder.loadTexts:
    cwnChangeReason.setDescription("The reason for the most recent change of a source of network clock, as indicated by the change in the value of 'ciscoWanChangeTimeStamp'. 'none' indicates that the source of network clock has not changed. 'lossOfLock' indicates that the clock source was changed because the network clocking hardware lost lock on the previous network clock source. 'lossOfActivity' indicates that the clock source was changed because the network clocking hardware detected a loss of activity on the previous network clock source. 'ncdpRestructure' indicates that the NCDP entity has changed the clock source as a result of a network-wide network clock distribution tree restructuring process. When the reason for a clock switchover is none of the above, the value of this object is 'other'.")


class _CwnChangeTimeStamp_Type(TimeStamp):
    """Custom type cwnChangeTimeStamp based on TimeStamp"""
    defaultValue = 0


_CwnChangeTimeStamp_Type.__name__ = "TimeStamp"
_CwnChangeTimeStamp_Object = MibScalar
cwnChangeTimeStamp = _CwnChangeTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 1, 7),
    _CwnChangeTimeStamp_Type()
)
cwnChangeTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwnChangeTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cwnChangeTimeStamp.setDescription("The value of sysUpTime when the most recent change of a source of network clock occurred. A value of 0 indicates that no such event has occurred since the instantiation of this object.")
_CwnRootClockSource_Type = ClockSourceIndex
_CwnRootClockSource_Object = MibScalar
cwnRootClockSource = _CwnRootClockSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 1, 8),
    _CwnRootClockSource_Type()
)
cwnRootClockSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwnRootClockSource.setStatus("current")
if mibBuilder.loadTexts:
    cwnRootClockSource.setDescription("The 'index' of the network clock source that is actively supplying network clock within the device. When the value of this variable is used as an index into the 'cwnAtmSourceTable' and the indicated clock source has 'cwnAtmSourceBestClockSource' with value 'true', then the indicated clock source is the root of some clock distribution tree.")
_CwnClockSource_ObjectIdentity = ObjectIdentity
cwnClockSource = _CwnClockSource_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 2)
)
_CwnClockSourceTable_Object = MibTable
cwnClockSourceTable = _CwnClockSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwnClockSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cwnClockSourceTable.setDescription("A table of network clock sources available to the managed system.")
_CwnClockSourceEntry_Object = MibTableRow
cwnClockSourceEntry = _CwnClockSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 2, 1, 1)
)
cwnClockSourceEntry.setIndexNames(
    (0, "CISCO-WAN-NCDP-MIB", "cwnClockSourceIndex"),
)
if mibBuilder.loadTexts:
    cwnClockSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwnClockSourceEntry.setDescription("An entry in this table contains an available clock source on the device. A source of network clock for the device may be an oscillator local to the device or a Building Integrated Timing Supply (BITS) port or an interface that supports synchronous clock recovery. An index is assigned by the device to uniquely identify each of the source of networking clock on the managed system. A description is associated with each clock source. This description gives detail information of this clock source. The management station should poll this table to obtain these 'cwnClockSourceIndex' and use these indexes to configure clock source in 'cwnManualSourceTable' or 'cwnAtmSourceTable'.")
_CwnClockSourceIndex_Type = ClockSourceIndex
_CwnClockSourceIndex_Object = MibTableColumn
cwnClockSourceIndex = _CwnClockSourceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 2, 1, 1, 1),
    _CwnClockSourceIndex_Type()
)
cwnClockSourceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwnClockSourceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwnClockSourceIndex.setDescription("An 'index' assigned by the device which uniquely identifies an available clock source on the device. ")
_CwnClockSourceDesc_Type = DisplayString
_CwnClockSourceDesc_Object = MibTableColumn
cwnClockSourceDesc = _CwnClockSourceDesc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 2, 1, 1, 2),
    _CwnClockSourceDesc_Type()
)
cwnClockSourceDesc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwnClockSourceDesc.setStatus("current")
if mibBuilder.loadTexts:
    cwnClockSourceDesc.setDescription("A description of the clock source associated with this entry. The description contains port/type information of this clock source. The format of this entry is implementation specific.")
_CwnInterfaceIndex_Type = InterfaceIndexOrZero
_CwnInterfaceIndex_Object = MibTableColumn
cwnInterfaceIndex = _CwnInterfaceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 2, 1, 1, 3),
    _CwnInterfaceIndex_Type()
)
cwnInterfaceIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwnInterfaceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwnInterfaceIndex.setDescription("If this variable has a non-zero value, this is the 'ifIndex' associated with this entry. The 'ifIndex' identifies an ATM Virtual Interface (ifType 'atmVirtual(149)'). If this variable has a value of 'zero', this entry is not associated with an 'ifIndex' and its type is identified by 'cwnOtherClockSource'.")


class _CwnOtherClockSource_Type(Integer32):
    """Custom type cwnOtherClockSource based on Integer32"""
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
          ("internalOscillator", 2),
          ("bitsClockE1", 3),
          ("bitsClockT1", 4))
    )


_CwnOtherClockSource_Type.__name__ = "Integer32"
_CwnOtherClockSource_Object = MibTableColumn
cwnOtherClockSource = _CwnOtherClockSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 2, 1, 1, 4),
    _CwnOtherClockSource_Type()
)
cwnOtherClockSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwnOtherClockSource.setStatus("current")
if mibBuilder.loadTexts:
    cwnOtherClockSource.setDescription("This variable identifies the type of a clock source that does not have an 'ifIndex' associated. This value is 'none(1) if 'cwnInterfaceIndex' contains a non-zero value. The value 'internalOscillator(1) indicates a clock source is an oscillator local to the device. The value 'bitsClockE1(2) indicates a Building Integrated Timing Supply (BITS) clock source on an E1 port. The value 'bitsClockT1(3) indicates a BITS clock source on a T1 port.")
_CwnManualSource_ObjectIdentity = ObjectIdentity
cwnManualSource = _CwnManualSource_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 3)
)
_CwnManualSourceTable_Object = MibTable
cwnManualSourceTable = _CwnManualSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cwnManualSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cwnManualSourceTable.setDescription("A table of network clock sources to be manually configured for the managed system.")
_CwnManualSourceEntry_Object = MibTableRow
cwnManualSourceEntry = _CwnManualSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 3, 1, 1)
)
cwnManualSourceEntry.setIndexNames(
    (0, "CISCO-WAN-NCDP-MIB", "cwnManualSourcePriority"),
)
if mibBuilder.loadTexts:
    cwnManualSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwnManualSourceEntry.setDescription("When the value of cwnDistributionMethod is 'manual', the managed system uses this table to select a source of network clock for the managed system from the entries in 'cwnClockSourceTable'. The management system uses 'cwnClockSourceIndex' to configure the associated clock source to be a primary, secondary or default clock source. A source of network clock for the device may be an oscillator local to the device or a Building Integrated Timing Supply (BITS) port or an interface that supports synchronous clock recovery. When the managed system initializes it creates a row for the device's default source of network clock, (the entry having 'cwnManualSourcePriority' with value 'default'). Only read operations is allowed on the columnar objects in this row. Other rows are created or destroyed by a management station or through the device's local management interface when a source of network clock is configured or removed. A row is not made active until a valid value for 'cwnManualSourceIndex' is supplied. A management station may perform a write operation on any columnar object while the row is active or not in service. ")


class _CwnManualSourcePriority_Type(Integer32):
    """Custom type cwnManualSourcePriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("primary", 1),
          ("secondary", 2),
          ("default", 3))
    )


_CwnManualSourcePriority_Type.__name__ = "Integer32"
_CwnManualSourcePriority_Object = MibTableColumn
cwnManualSourcePriority = _CwnManualSourcePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 3, 1, 1, 1),
    _CwnManualSourcePriority_Type()
)
cwnManualSourcePriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwnManualSourcePriority.setStatus("current")
if mibBuilder.loadTexts:
    cwnManualSourcePriority.setDescription("A value used to configure an available network clock source to be primary, secondary or default manual clock source.")
_CwnManualSourceIndex_Type = ClockSourceIndex
_CwnManualSourceIndex_Object = MibTableColumn
cwnManualSourceIndex = _CwnManualSourceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 3, 1, 1, 2),
    _CwnManualSourceIndex_Type()
)
cwnManualSourceIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwnManualSourceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwnManualSourceIndex.setDescription("An 'index' value used to identify the primary, secondary ,or default manual clock source.")
_CwnManualClockHealth_Type = ClockHealthStatus
_CwnManualClockHealth_Object = MibTableColumn
cwnManualClockHealth = _CwnManualClockHealth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 3, 1, 1, 3),
    _CwnManualClockHealth_Type()
)
cwnManualClockHealth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwnManualClockHealth.setStatus("current")
if mibBuilder.loadTexts:
    cwnManualClockHealth.setDescription("The health of the clock source.")
_CwnManualRowStatus_Type = RowStatus
_CwnManualRowStatus_Object = MibTableColumn
cwnManualRowStatus = _CwnManualRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 3, 1, 1, 4),
    _CwnManualRowStatus_Type()
)
cwnManualRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwnManualRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwnManualRowStatus.setDescription("The status of this conceptual row.")
_CwnAtmSource_ObjectIdentity = ObjectIdentity
cwnAtmSource = _CwnAtmSource_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 4)
)
_CwnAtmSourceTable_Object = MibTable
cwnAtmSourceTable = _CwnAtmSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cwnAtmSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmSourceTable.setDescription("A table of configured network clock sources advertised by this managed system when using NCDP.")
_CwnAtmSourceEntry_Object = MibTableRow
cwnAtmSourceEntry = _CwnAtmSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 4, 1, 1)
)
cwnAtmSourceEntry.setIndexNames(
    (0, "CISCO-WAN-NCDP-MIB", "cwnClockSourceIndex"),
)
if mibBuilder.loadTexts:
    cwnAtmSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmSourceEntry.setDescription("Network clock status for sources of network clock identified by 'cwnClockSourceIndex' and used by the managed system when the value of 'cwnDistributionMethod' is 'ncdp'. The managed device selects one entry in this table to advertise as the best available clock source for the device. Cooperating NCDP protocol entities select the best available clock source among those advertised within the cooperating group and build a clock distribution tree rooted at that clock source. When the value of 'cwnRootClockSource' is used as an index into this table and the indicated clock source has 'cwnAtmSourceBestClockSource' with value 'true' then the indicated clock source is the root of some clock distribution tree. If only one such root exists on all participating devices in the network, then it is the root of a network wide clock distribution tree. When the managed system initializes it creates a row for the device's default source of network clock. This row cannot be destroyed by a management station. Within this row a write operation is only allowed on the 'cwnAtmSourcePriority' object. The status of this row is always active. The default source can always be found by issuing a read operation on the row within 'cwnManualSourceTable' that has 'default' as the value of 'cwnManualSourcePriority'. The other rows are created or destroyed by a management station or through the device's local management interface when a source of network clock is configured or removed. The values of 'cwnAtmSourcePriority', 'cwnAtmSourceStratum' and 'cwnAtmSourcePRSReference' collectively describe a source of network clock. They are the three components of a vector used as an input to the NCDP algorithm to make clock source selection decisions.")
_CwnAtmSourceBestClockSource_Type = TruthValue
_CwnAtmSourceBestClockSource_Object = MibTableColumn
cwnAtmSourceBestClockSource = _CwnAtmSourceBestClockSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 4, 1, 1, 1),
    _CwnAtmSourceBestClockSource_Type()
)
cwnAtmSourceBestClockSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwnAtmSourceBestClockSource.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmSourceBestClockSource.setDescription("An indication of whether this is the best clock source being advertised.")


class _CwnAtmSourcePriority_Type(Integer32):
    """Custom type cwnAtmSourcePriority based on Integer32"""
    defaultValue = 128

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CwnAtmSourcePriority_Type.__name__ = "Integer32"
_CwnAtmSourcePriority_Object = MibTableColumn
cwnAtmSourcePriority = _CwnAtmSourcePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 4, 1, 1, 2),
    _CwnAtmSourcePriority_Type()
)
cwnAtmSourcePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwnAtmSourcePriority.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmSourcePriority.setDescription("The network-wide priority of this clock source if configured as a source of network clock for NCDP. The highest priority clock source is that clock source having the lowest positive numeric value. The clock source with the highest priority is selected as the root of the clock distribution tree by the NCDP algorithm. If more that one clock source is configured with with the same priority the NCDP algorithm uses the value 'cwnAtmSourceStratum' as a tiebreaker.")


class _CwnAtmSourceStratum_Type(ClockStratum):
    """Custom type cwnAtmSourceStratum based on ClockStratum"""
    defaultValue = 4


_CwnAtmSourceStratum_Type.__name__ = "ClockStratum"
_CwnAtmSourceStratum_Object = MibTableColumn
cwnAtmSourceStratum = _CwnAtmSourceStratum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 4, 1, 1, 3),
    _CwnAtmSourceStratum_Type()
)
cwnAtmSourceStratum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwnAtmSourceStratum.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmSourceStratum.setDescription("The stratum level associated with this clock source if configured as a source of network clock for NCDP. If the value of this object is used as a tiebreaker , the lower of the given values is the winner. If the values are the same, the value of 'cwnAtmSourcePRSReference' is used as a tiebreaker by the NCDP algorithm.")


class _CwnAtmSourcePRSReference_Type(Integer32):
    """Custom type cwnAtmSourcePRSReference based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("internal", 1),
          ("external", 2))
    )


_CwnAtmSourcePRSReference_Type.__name__ = "Integer32"
_CwnAtmSourcePRSReference_Object = MibTableColumn
cwnAtmSourcePRSReference = _CwnAtmSourcePRSReference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 4, 1, 1, 4),
    _CwnAtmSourcePRSReference_Type()
)
cwnAtmSourcePRSReference.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwnAtmSourcePRSReference.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmSourcePRSReference.setDescription("An value that identifies the Primary Reference Source that the network clock available from this source is traceable to if configured as a source of network clock for NCDP. The object takes the value 'internal' when the PRS for this source is an onboard oscillator local to the device. For any other cases the value 'external' is used. If the value of this object is used as a tiebreaker by the algorithm,'external' wins over 'internal'. All 'external' sources of network clock are assumed to be traceable to the same PRS by the NCDP protocol entity.")
_CwnAtmSourceClockHealth_Type = ClockHealthStatus
_CwnAtmSourceClockHealth_Object = MibTableColumn
cwnAtmSourceClockHealth = _CwnAtmSourceClockHealth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 4, 1, 1, 5),
    _CwnAtmSourceClockHealth_Type()
)
cwnAtmSourceClockHealth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwnAtmSourceClockHealth.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmSourceClockHealth.setDescription("The health of the clock source.")
_CwnAtmSourceRowStatus_Type = RowStatus
_CwnAtmSourceRowStatus_Object = MibTableColumn
cwnAtmSourceRowStatus = _CwnAtmSourceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 4, 1, 1, 6),
    _CwnAtmSourceRowStatus_Type()
)
cwnAtmSourceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwnAtmSourceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmSourceRowStatus.setDescription("The status of this conceptual row.")
_CwnAtmInterface_ObjectIdentity = ObjectIdentity
cwnAtmInterface = _CwnAtmInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 5)
)
_CwnAtmInterfaceTable_Object = MibTable
cwnAtmInterfaceTable = _CwnAtmInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cwnAtmInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmInterfaceTable.setDescription("A table containing the status of NCDP on the device's ATM Network-to-Network(NNI) interfaces.")
_CwnAtmInterfaceEntry_Object = MibTableRow
cwnAtmInterfaceEntry = _CwnAtmInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 5, 1, 1)
)
cwnAtmInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwnAtmInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmInterfaceEntry.setDescription("An entry in this table contains the status of NCDP on an ATM Netowrk-to-Network (NNI) interface. A row in this table is created by the managed system and disappears when the associated entity disappears. When a row is created all of the row objects are instantiated. Each entry identified by 'ifIndex' is of ifType 'atmvirtual(149)'. ")


class _CwnAtmInterfaceEnable_Type(TruthValue):
    """Custom type cwnAtmInterfaceEnable based on TruthValue"""
    defaultValue = 1


_CwnAtmInterfaceEnable_Type.__name__ = "TruthValue"
_CwnAtmInterfaceEnable_Object = MibTableColumn
cwnAtmInterfaceEnable = _CwnAtmInterfaceEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 5, 1, 1, 1),
    _CwnAtmInterfaceEnable_Type()
)
cwnAtmInterfaceEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwnAtmInterfaceEnable.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmInterfaceEnable.setDescription("An indication of whether NCDP is presently running on an ATM Network-to-Network interface. When NCDP is enabled for an interface, the interface is an active member of the clock distribution topology. After this object is instantiated by the agent the managed system initializes the value of this object to 'true'. By default, all Network-to-Network interfaces participate in NCDP until it's disabled by setting the value of this object to 'false'.")


class _CwnAtmInterfaceAdminWeight_Type(Integer32):
    """Custom type cwnAtmInterfaceAdminWeight based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16777215),
    )


_CwnAtmInterfaceAdminWeight_Type.__name__ = "Integer32"
_CwnAtmInterfaceAdminWeight_Object = MibTableColumn
cwnAtmInterfaceAdminWeight = _CwnAtmInterfaceAdminWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 5, 1, 1, 2),
    _CwnAtmInterfaceAdminWeight_Type()
)
cwnAtmInterfaceAdminWeight.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwnAtmInterfaceAdminWeight.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmInterfaceAdminWeight.setDescription("A weight metric used by the NCDP protocol entity and associated with a physical interface that supports synchronous clock recovery. When NCDP is enabled for the physical interface the value of this object is used by NCDP algorithms during tree computations. The lower the administrative weight, the more attractive the given link is to the NCDP algorithm. If the weight of a link is changed, it can cause the NCDP protocol entity to reconstruct the clock distribution tree.")


class _CwnAtmInterfaceVpi_Type(Integer32):
    """Custom type cwnAtmInterfaceVpi based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwnAtmInterfaceVpi_Type.__name__ = "Integer32"
_CwnAtmInterfaceVpi_Object = MibTableColumn
cwnAtmInterfaceVpi = _CwnAtmInterfaceVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 5, 1, 1, 3),
    _CwnAtmInterfaceVpi_Type()
)
cwnAtmInterfaceVpi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwnAtmInterfaceVpi.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmInterfaceVpi.setDescription("The Virtual Path Identifier(VPI) value of the Virtual Channel Connection(VCC) supporting the NCDP entity at this ATM interface. If the values of 'cwnAtmInterfaceVpi' and 'cwnAtmInterfaceVci' are both equal to zero then the NCDP entity is not supported at this ATM interface.")


class _CwnAtmInterfaceVci_Type(Integer32):
    """Custom type cwnAtmInterfaceVci based on Integer32"""
    defaultValue = 34

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwnAtmInterfaceVci_Type.__name__ = "Integer32"
_CwnAtmInterfaceVci_Object = MibTableColumn
cwnAtmInterfaceVci = _CwnAtmInterfaceVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 1, 5, 1, 1, 4),
    _CwnAtmInterfaceVci_Type()
)
cwnAtmInterfaceVci.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwnAtmInterfaceVci.setStatus("current")
if mibBuilder.loadTexts:
    cwnAtmInterfaceVci.setDescription("The Virtual Channel Identifier(VCI) value of the VCC supporting the NCDP entity at this ATM interface. If the values of 'cwnAtmInterfaceVpi' and 'cwnAtmInterfaceVci' are both equal to zero then the NCDP entity is not supported at this ATM interface.")
_CiscoWanNcdpMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoWanNcdpMIBNotificationPrefix = _CiscoWanNcdpMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 2)
)
_CiscoWanNcdpMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoWanNcdpMIBNotifications = _CiscoWanNcdpMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 2, 0)
)
_CiscoWanNcdpMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanNcdpMIBConformance = _CiscoWanNcdpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 3)
)
_CiscoWanNcdpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanNcdpMIBCompliances = _CiscoWanNcdpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 3, 1)
)
_CiscoWanNcdpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanNcdpMIBGroups = _CiscoWanNcdpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 3, 2)
)

# Managed Objects groups

ciscoWanNcdpGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 3, 2, 1)
)
ciscoWanNcdpGlobalGroup.setObjects(
      *(("CISCO-WAN-NCDP-MIB", "cwnDistributionMethod"),
        ("CISCO-WAN-NCDP-MIB", "cwnNodeStratum"),
        ("CISCO-WAN-NCDP-MIB", "cwnMaxDiameter"),
        ("CISCO-WAN-NCDP-MIB", "cwnMessageInterval"),
        ("CISCO-WAN-NCDP-MIB", "cwnHoldTime"),
        ("CISCO-WAN-NCDP-MIB", "cwnChangeReason"),
        ("CISCO-WAN-NCDP-MIB", "cwnChangeTimeStamp"),
        ("CISCO-WAN-NCDP-MIB", "cwnRootClockSource"))
)
if mibBuilder.loadTexts:
    ciscoWanNcdpGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanNcdpGlobalGroup.setDescription("This group contains global objects providing for management of network clock distribution and NCDP entities.")

ciscoWanNcdpClockSourceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 3, 2, 2)
)
ciscoWanNcdpClockSourceGroup.setObjects(
      *(("CISCO-WAN-NCDP-MIB", "cwnClockSourceDesc"),
        ("CISCO-WAN-NCDP-MIB", "cwnInterfaceIndex"),
        ("CISCO-WAN-NCDP-MIB", "cwnOtherClockSource"))
)
if mibBuilder.loadTexts:
    ciscoWanNcdpClockSourceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanNcdpClockSourceGroup.setDescription("This group contains the available clock source on the managed system.")

ciscoWanNcdpManualGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 3, 2, 3)
)
ciscoWanNcdpManualGroup.setObjects(
      *(("CISCO-WAN-NCDP-MIB", "cwnManualSourceIndex"),
        ("CISCO-WAN-NCDP-MIB", "cwnManualClockHealth"),
        ("CISCO-WAN-NCDP-MIB", "cwnManualRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoWanNcdpManualGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanNcdpManualGroup.setDescription("This group contains objects for manual configuration of clock sources on the managed system.")

ciscoWanNcdpAtmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 3, 2, 4)
)
ciscoWanNcdpAtmGroup.setObjects(
      *(("CISCO-WAN-NCDP-MIB", "cwnAtmSourceBestClockSource"),
        ("CISCO-WAN-NCDP-MIB", "cwnAtmSourcePriority"),
        ("CISCO-WAN-NCDP-MIB", "cwnAtmSourceStratum"),
        ("CISCO-WAN-NCDP-MIB", "cwnAtmSourcePRSReference"),
        ("CISCO-WAN-NCDP-MIB", "cwnAtmSourceClockHealth"),
        ("CISCO-WAN-NCDP-MIB", "cwnAtmSourceRowStatus"),
        ("CISCO-WAN-NCDP-MIB", "cwnAtmInterfaceEnable"),
        ("CISCO-WAN-NCDP-MIB", "cwnAtmInterfaceAdminWeight"),
        ("CISCO-WAN-NCDP-MIB", "cwnAtmInterfaceVpi"),
        ("CISCO-WAN-NCDP-MIB", "cwnAtmInterfaceVci"))
)
if mibBuilder.loadTexts:
    ciscoWanNcdpAtmGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanNcdpAtmGroup.setDescription("This group contains objects for configuration of NCDP entity on an ATM platform.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 223, 3, 1, 1)
)
ciscoWanMIBCompliance.setObjects(
      *(("CISCO-WAN-NCDP-MIB", "ciscoWanNcdpGlobalGroup"),
        ("CISCO-WAN-NCDP-MIB", "ciscoWanNcdpClockSourceGroup"),
        ("CISCO-WAN-NCDP-MIB", "ciscoWanNcdpManualGroup"),
        ("CISCO-WAN-NCDP-MIB", "ciscoWanNcdpAtmGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanMIBCompliance.setDescription("The compliance statement for SNMPv2 entities which implement network clock distribution methods and NCDP.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-NCDP-MIB",
    **{"ClockStratum": ClockStratum,
       "ClockHealthStatus": ClockHealthStatus,
       "ClockSourceIndex": ClockSourceIndex,
       "ciscoWanNcdpMIB": ciscoWanNcdpMIB,
       "cwnMIBObjects": cwnMIBObjects,
       "cwnGlobal": cwnGlobal,
       "cwnDistributionMethod": cwnDistributionMethod,
       "cwnNodeStratum": cwnNodeStratum,
       "cwnMaxDiameter": cwnMaxDiameter,
       "cwnMessageInterval": cwnMessageInterval,
       "cwnHoldTime": cwnHoldTime,
       "cwnChangeReason": cwnChangeReason,
       "cwnChangeTimeStamp": cwnChangeTimeStamp,
       "cwnRootClockSource": cwnRootClockSource,
       "cwnClockSource": cwnClockSource,
       "cwnClockSourceTable": cwnClockSourceTable,
       "cwnClockSourceEntry": cwnClockSourceEntry,
       "cwnClockSourceIndex": cwnClockSourceIndex,
       "cwnClockSourceDesc": cwnClockSourceDesc,
       "cwnInterfaceIndex": cwnInterfaceIndex,
       "cwnOtherClockSource": cwnOtherClockSource,
       "cwnManualSource": cwnManualSource,
       "cwnManualSourceTable": cwnManualSourceTable,
       "cwnManualSourceEntry": cwnManualSourceEntry,
       "cwnManualSourcePriority": cwnManualSourcePriority,
       "cwnManualSourceIndex": cwnManualSourceIndex,
       "cwnManualClockHealth": cwnManualClockHealth,
       "cwnManualRowStatus": cwnManualRowStatus,
       "cwnAtmSource": cwnAtmSource,
       "cwnAtmSourceTable": cwnAtmSourceTable,
       "cwnAtmSourceEntry": cwnAtmSourceEntry,
       "cwnAtmSourceBestClockSource": cwnAtmSourceBestClockSource,
       "cwnAtmSourcePriority": cwnAtmSourcePriority,
       "cwnAtmSourceStratum": cwnAtmSourceStratum,
       "cwnAtmSourcePRSReference": cwnAtmSourcePRSReference,
       "cwnAtmSourceClockHealth": cwnAtmSourceClockHealth,
       "cwnAtmSourceRowStatus": cwnAtmSourceRowStatus,
       "cwnAtmInterface": cwnAtmInterface,
       "cwnAtmInterfaceTable": cwnAtmInterfaceTable,
       "cwnAtmInterfaceEntry": cwnAtmInterfaceEntry,
       "cwnAtmInterfaceEnable": cwnAtmInterfaceEnable,
       "cwnAtmInterfaceAdminWeight": cwnAtmInterfaceAdminWeight,
       "cwnAtmInterfaceVpi": cwnAtmInterfaceVpi,
       "cwnAtmInterfaceVci": cwnAtmInterfaceVci,
       "ciscoWanNcdpMIBNotificationPrefix": ciscoWanNcdpMIBNotificationPrefix,
       "ciscoWanNcdpMIBNotifications": ciscoWanNcdpMIBNotifications,
       "ciscoWanNcdpMIBConformance": ciscoWanNcdpMIBConformance,
       "ciscoWanNcdpMIBCompliances": ciscoWanNcdpMIBCompliances,
       "ciscoWanMIBCompliance": ciscoWanMIBCompliance,
       "ciscoWanNcdpMIBGroups": ciscoWanNcdpMIBGroups,
       "ciscoWanNcdpGlobalGroup": ciscoWanNcdpGlobalGroup,
       "ciscoWanNcdpClockSourceGroup": ciscoWanNcdpClockSourceGroup,
       "ciscoWanNcdpManualGroup": ciscoWanNcdpManualGroup,
       "ciscoWanNcdpAtmGroup": ciscoWanNcdpAtmGroup}
)
