# SNMP MIB module (CISCO-ATM-NETWORK-CLOCK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-NETWORK-CLOCK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:12 2026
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

ciscoAtmNetworkClockMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121)
)
if mibBuilder.loadTexts:
    ciscoAtmNetworkClockMIB.setRevisions(
        ("2008-02-18 00:00",
         "2001-12-11 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmNetworkClockMIB.setLastUpdated("200802180000Z")
if mibBuilder.loadTexts:
    ciscoAtmNetworkClockMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoAtmNetworkClockMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmNetworkClockMIB.setDescription("The MIB module for management of network clock distribution and the Network Clock Distribution Protocol (NCDP) in Cisco devices. In the context of this MIB 'network clock' refers to the clock signal that is used to time the physical interfaces. Network clock distribution refers to the distribution of a clock signal through a device and between devices for use by the physical interfaces. (See Bell Communications Research, GR-1244-CORE, 'Clocks for the Synchronized Network: Common Generic Criteria' and Bell Communications Research, GR-436-CORE, 'Digital Network Synchronization Plan'). NCDP is used to configure the network clocking hardware of the platform on which an NCDP entity exists. The underlying network clocking hardware in turn distributes a clock signal through the device for use by the physical interfaces. When all of the interfaces that support synchronous clock recovery in a network are timed to one master clock signal, the network is said to be synchronized. NCDP protocol entities residing on adjacent devices cooperate through the exchange of protocol messages to construct a spanning network clock distribution tree. The tree preserves the synchronous digital hierarchy. After NCDP has determined that its algorithm has converged it superimposes the clock distribution tree on the underlying network and the result is a synchronized network.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CncStratum(TextualConvention, Integer32):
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
        *(("s1", 1),
          ("s2e", 2),
          ("s2", 3),
          ("s3e", 4),
          ("s3", 5),
          ("s4e", 6),
          ("s4", 7),
          ("other", 8))
    )

    if mibBuilder.loadTexts:
        description = "The stratum level associated with a source of network clock or a device. (See American National Standards Institute, ANSI T1.101, 'Synchronization Interface for Digital Networks' and Bell Communications Research, GR-436-CORE, 'Digital Network Synchronization Plan' for more detailed information.)"


class CncHealth(TextualConvention, Integer32):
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
        description = "The health of a source of network clock. A value of 'good' indicates that a given source of network clock is known by the managed system to be good. A value of 'bad' indicates that a given source of network clock is known by the managed system to be bad. A value of 'unknown' indicates that the health of the source of network clock is unknown to the managed system."


# MIB Managed Objects in the order of their OIDs

_CiscoAtmNetworkClockMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmNetworkClockMIBObjects = _CiscoAtmNetworkClockMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1)
)
_CncGlobal_ObjectIdentity = ObjectIdentity
cncGlobal = _CncGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 1)
)


class _CncDistributionMethod_Type(Integer32):
    """Custom type cncDistributionMethod based on Integer32"""
    defaultValue = 2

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


_CncDistributionMethod_Type.__name__ = "Integer32"
_CncDistributionMethod_Object = MibScalar
cncDistributionMethod = _CncDistributionMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 1, 1),
    _CncDistributionMethod_Type()
)
cncDistributionMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cncDistributionMethod.setStatus("current")
if mibBuilder.loadTexts:
    cncDistributionMethod.setDescription("The method used to distribute network clock for the device. When the mode of operation is 'ncdp', the services provided by the NCDP entity are in use. When this is the case, NCDP entities residing on adjacent nodes exchange protocol messages that are used by the resident NCDP entity to select clock source such that a network-wide clock distribution tree is constructed. When the mode of operation is manual, the NCDP entity is not in use and sources of network clock are statically configured. When this is the case, the construction of a network-wide clock distribution tree is done manually by a network administrator or NMS application.")


class _CncNotificationOnChange_Type(TruthValue):
    """Custom type cncNotificationOnChange based on TruthValue"""
    defaultValue = 1


_CncNotificationOnChange_Type.__name__ = "TruthValue"
_CncNotificationOnChange_Object = MibScalar
cncNotificationOnChange = _CncNotificationOnChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 1, 2),
    _CncNotificationOnChange_Type()
)
cncNotificationOnChange.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cncNotificationOnChange.setStatus("current")
if mibBuilder.loadTexts:
    cncNotificationOnChange.setDescription("The value of this object determines whether a notification should be generated due to a change in the device's root clock source (given by the value of cncRootClockSource). A value of 'true' enables the generation of notifications; 'false' disables notification generation.")
_CncNodeStratum_Type = CncStratum
_CncNodeStratum_Object = MibScalar
cncNodeStratum = _CncNodeStratum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 1, 3),
    _CncNodeStratum_Type()
)
cncNodeStratum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cncNodeStratum.setStatus("current")
if mibBuilder.loadTexts:
    cncNodeStratum.setDescription("The stratum at which the device exists in the Synchronous Digital Hierarchy (See American National Standards Institute, ANSI T1.101, 'Synchronization Interface for Digital Networks' and Bell Communications Research, GR-436-CORE, 'Digital Network Synchronization Plan' for more detailed information regarding stratum.). The resident NCDP entity uses the value of this object to enforce the network clock distribution stratum hierarchy. This object is only used by the NCDP protocol entity.")


class _CncNcdpMaxDiameter_Type(Integer32):
    """Custom type cncNcdpMaxDiameter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3, 255),
    )


_CncNcdpMaxDiameter_Type.__name__ = "Integer32"
_CncNcdpMaxDiameter_Object = MibScalar
cncNcdpMaxDiameter = _CncNcdpMaxDiameter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 1, 4),
    _CncNcdpMaxDiameter_Type()
)
cncNcdpMaxDiameter.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cncNcdpMaxDiameter.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpMaxDiameter.setDescription("The maximum possible height of a network clock distribution tree in the network. (Alternatively this is known as the maximum diameter of the network of devices that are participating in NCDP.) If all of the nodes in the network are participating in the protocol then the maximum height of the network clock distribution tree is exactly the maximum diameter of the network. If a proper subset of the nodes are participating in the NCDP then the maximum height of a network clock distribution tree is the maximum diameter of the subnetwork induced by the removal of the non-participating nodes and their associated links. The NCDP protocol entity uses the value of this object to determine when the NCDP algorithm has converged. All devices participating in NCDP within the bounds of the network must use the same value for maximum network diameter for the NCDP algorithm to operate properly. If the value of this object is set too small the resultant network may exhibit unstable clocking characteristics and may constantly switch clock sources. If the value is much larger than the network diameter, the algorithm will take longer to declare convergence than if the diameter were set closer to the actual maximum network diameter, the result being that it will take longer for the network to resynchronize after a switchover to a secondary clock source located on a secondary device. This object is only used by the NCDP protocol entity.")


class _CncNcdpMessageInterval_Type(Integer32):
    """Custom type cncNcdpMessageInterval based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(75, 60000),
    )


_CncNcdpMessageInterval_Type.__name__ = "Integer32"
_CncNcdpMessageInterval_Object = MibScalar
cncNcdpMessageInterval = _CncNcdpMessageInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 1, 5),
    _CncNcdpMessageInterval_Type()
)
cncNcdpMessageInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cncNcdpMessageInterval.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpMessageInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cncNcdpMessageInterval.setDescription("The interval at which NCDP configuration PDUs are to be generated. The message interval directly affects the convergence time of the NCDP algorithm. Convergence time is equal to the max network diameter * message interval + transmission delays + the time a configuration PDU is spent being processed in each device. Thus if transmission delays and processing delays are both close to 0, the convergence time is approximately ( max network diameter * message interval ) milliseconds. The value of cncNcdpHoldTime should normally match the value of this object. This object is only used by the NCDP protocol entity.")


class _CncNcdpHoldTime_Type(Integer32):
    """Custom type cncNcdpHoldTime based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(75, 60000),
    )


_CncNcdpHoldTime_Type.__name__ = "Integer32"
_CncNcdpHoldTime_Object = MibScalar
cncNcdpHoldTime = _CncNcdpHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 1, 6),
    _CncNcdpHoldTime_Type()
)
cncNcdpHoldTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cncNcdpHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpHoldTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cncNcdpHoldTime.setDescription("The delay between the transmission of NCDP configuration PDUs. The hold time is used to limit the transmission of NCDP configuration PDUs out of an interface to a maximum of one configuration PDU per hold time interval per interface. The value of this object should normally be set to match the value of cncNcdpMessageInterval. If the value of this object is higher than the value of cncNcdpMessageInterval, NCDP configuration PDUs will end up being propagated at the rate specified by the value of this object instead. This object is only used by the NCDP protocol entity.")


class _CncSourceChangeReason_Type(Integer32):
    """Custom type cncSourceChangeReason based on Integer32"""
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
          ("lossOfLock", 2),
          ("lossOfActivity", 3),
          ("ncdpRestructure", 4),
          ("other", 5))
    )


_CncSourceChangeReason_Type.__name__ = "Integer32"
_CncSourceChangeReason_Object = MibScalar
cncSourceChangeReason = _CncSourceChangeReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 1, 7),
    _CncSourceChangeReason_Type()
)
cncSourceChangeReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cncSourceChangeReason.setStatus("current")
if mibBuilder.loadTexts:
    cncSourceChangeReason.setDescription("The reason for the most recent change of a source of network clock, as indicated by the change in the value of cncSourceChangeTimeStamp. 'none' indicates that the source of network clock has not changed. 'lossOfLock' indicates that the clock source was changed because the network clocking hardware lost lock on the previous network clock source. 'lossOfActivity' indicates that the clock source was changed because the network clocking hardware detected a loss of activity on the previous network clock source. 'ncdpRestructure' indicates that the NCDP entity has changed the clock source as a result of a network-wide network clock distribution tree restructuring process. When the reason for a clock switchover is none of the above, the value of this object is 'other'.")


class _CncSourceChangeTimeStamp_Type(TimeStamp):
    """Custom type cncSourceChangeTimeStamp based on TimeStamp"""
    defaultValue = 0


_CncSourceChangeTimeStamp_Type.__name__ = "TimeStamp"
_CncSourceChangeTimeStamp_Object = MibScalar
cncSourceChangeTimeStamp = _CncSourceChangeTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 1, 8),
    _CncSourceChangeTimeStamp_Type()
)
cncSourceChangeTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cncSourceChangeTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cncSourceChangeTimeStamp.setDescription("The value of sysUpTime when the most recent change of a source of network clock occurred. A value of 0 indicates that no such event has occurred since the instantiation of this object.")
_CncRootClockSource_Type = PhysicalIndex
_CncRootClockSource_Object = MibScalar
cncRootClockSource = _CncRootClockSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 1, 9),
    _CncRootClockSource_Type()
)
cncRootClockSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cncRootClockSource.setStatus("current")
if mibBuilder.loadTexts:
    cncRootClockSource.setDescription("The entPhysicalIndex of the network clock source that is actively supplying network clock within the device.")
_CncManualSource_ObjectIdentity = ObjectIdentity
cncManualSource = _CncManualSource_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 2)
)
_CncManualSourceTable_Object = MibTable
cncManualSourceTable = _CncManualSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cncManualSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cncManualSourceTable.setDescription("A table of network clock sources available to the managed system.")
_CncManualSourceEntry_Object = MibTableRow
cncManualSourceEntry = _CncManualSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 2, 1, 1)
)
cncManualSourceEntry.setIndexNames(
    (0, "CISCO-ATM-NETWORK-CLOCK-MIB", "cncManualSourcePriority"),
)
if mibBuilder.loadTexts:
    cncManualSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cncManualSourceEntry.setDescription("Network clock status and statistics for sources of network clock. When the value of cncDistributionMethod is 'manual', the managed system uses this table to select a source of network clock for the managed system. Within this table a physical entity that is a source of network clock is identified by cncManualSourceId. Table entries are indexed by priority (cncManualSourcePriority). A source of network clock for the device may be an oscillator local to the device, a Building Integrated Timing Supply (BITS) port or an interface that supports synchronous clock recovery. (BITS is explained in more detail in Bell Communications Research, GR-436-CORE, 'Digital Network Synchronization Plan'.) When the managed system initializes it creates a row for the device's default source of network clock, (the entry having cncManualSourcePriority with value 'default'). The only operations allowed on the columnar objects in this particular row are read operations. Other rows are created or destroyed by a management station or through the device's local management interface when a source of network clock is configured or removed. When a management station creates a row it creates it explicitly using RowStatus with either createAndGo or createAndWait. A row is not made active until a valid value for cncManualSourceId is supplied. A management station may perform a write operation on any columnar object while the row is active or not in service. The value of any instance of cncManualSourceId located in the table is unique except when the value refers to the device's default source of network clock; any instance of cncManualSourceId within the table may have this value at any time.")


class _CncManualSourcePriority_Type(Integer32):
    """Custom type cncManualSourcePriority based on Integer32"""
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


_CncManualSourcePriority_Type.__name__ = "Integer32"
_CncManualSourcePriority_Object = MibTableColumn
cncManualSourcePriority = _CncManualSourcePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 2, 1, 1, 1),
    _CncManualSourcePriority_Type()
)
cncManualSourcePriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cncManualSourcePriority.setStatus("current")
if mibBuilder.loadTexts:
    cncManualSourcePriority.setDescription("A value used to identify a source of network clock available to the device's manual network clock selection algorithm.")
_CncManualSourceId_Type = PhysicalIndex
_CncManualSourceId_Object = MibTableColumn
cncManualSourceId = _CncManualSourceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 2, 1, 1, 2),
    _CncManualSourceId_Type()
)
cncManualSourceId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cncManualSourceId.setStatus("current")
if mibBuilder.loadTexts:
    cncManualSourceId.setDescription("The entPhysicalIndex that uniquely identifies a source of network clock within the managed system.")
_CncManualSourceHealth_Type = CncHealth
_CncManualSourceHealth_Object = MibTableColumn
cncManualSourceHealth = _CncManualSourceHealth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 2, 1, 1, 3),
    _CncManualSourceHealth_Type()
)
cncManualSourceHealth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cncManualSourceHealth.setStatus("current")
if mibBuilder.loadTexts:
    cncManualSourceHealth.setDescription("The health of the clock source identified by cncManualSourceId.")
_CncManualRowStatus_Type = RowStatus
_CncManualRowStatus_Object = MibTableColumn
cncManualRowStatus = _CncManualRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 2, 1, 1, 4),
    _CncManualRowStatus_Type()
)
cncManualRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cncManualRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cncManualRowStatus.setDescription("The status of this conceptual row.")
_CncNcdpSource_ObjectIdentity = ObjectIdentity
cncNcdpSource = _CncNcdpSource_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 3)
)
_CncNcdpSourceTable_Object = MibTable
cncNcdpSourceTable = _CncNcdpSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cncNcdpSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpSourceTable.setDescription("A table of configured network clock sources available to the managed system for use by the NCDP protocol entity.")
_CncNcdpSourceEntry_Object = MibTableRow
cncNcdpSourceEntry = _CncNcdpSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 3, 1, 1)
)
cncNcdpSourceEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cncNcdpSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpSourceEntry.setDescription("Network clock status and statistics for sources of network clock identified by entPhysicalIndex and used by the managed system when the value of cncDistributionMethod is 'ncdp'. A source of network clock for the device may be an oscillator local to the device, a Building Integrated Timing Supply (BITS) port or an interface that supports synchronous clock recovery. (BITS is explained in more detail in Bell Communications Research, GR-436-CORE, 'Digital Network Synchronization Plan'.) The NCDP protocol entity selects one entry in this table to advertise as the best available clock source for the device. Cooperating NCDP protocol entities select the best available clock source among those advertised within the cooperating group and build a clock distribution tree rooted at that clock source. When the value of cncRootClockSource is used as an index into this table and the indicated clock source has cncNcdpBestClockSource with value 'true' then the indicated clock source is the root of some clock distribution tree. If only one such root exists on all participating devices in the network, then it is the root of a network wide clock distribution tree. When the managed system initializes it creates a row for the device's default source of network clock. This row cannot be destroyed by a management station. Within this row a write operation is only allowed on the cncNcdpPriority object; only read operations are allowed on all other columnar objects within this specific row. The status of this row is always active. The default source can always be found by issuing a read operation on the row within cncManualSourceTable indexed by 'default' (as the value of cncManualSourcePriority). The cncManualSourceId object contains the entPhysicalIndex of the default source of network clock and identifies it within this table. Other rows are created or destroyed by a management station or through the device's local management interface when a source of network clock is configured or removed. When a management station creates a row it creates it explicitly using RowStatus with either createAndGo or createAndWait. A row is not made active until all read-create objects not having default values are properly initialized. The values of cncNcdpPriority, cncNcdpStratum and cncNcdpPRSReference collectively describe a source of network clock, that is they are three components of a vector used as an input to the NCDP algorithm to make clock source selection decisions. The management station must make the row notInService before changing the values of any of these objects.")
_CncNcdpBestClockSource_Type = TruthValue
_CncNcdpBestClockSource_Object = MibTableColumn
cncNcdpBestClockSource = _CncNcdpBestClockSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 3, 1, 1, 1),
    _CncNcdpBestClockSource_Type()
)
cncNcdpBestClockSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cncNcdpBestClockSource.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpBestClockSource.setDescription("An indication of whether the NCDP entity is presently advertising this clock source as the best clock source available in this table.")


class _CncNcdpPriority_Type(Integer32):
    """Custom type cncNcdpPriority based on Integer32"""
    defaultValue = 128

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CncNcdpPriority_Type.__name__ = "Integer32"
_CncNcdpPriority_Object = MibTableColumn
cncNcdpPriority = _CncNcdpPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 3, 1, 1, 2),
    _CncNcdpPriority_Type()
)
cncNcdpPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cncNcdpPriority.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpPriority.setDescription("The network-wide priority of this clock source if configured as a source of network clock for NCDP. The highest priority clock source is that clock source having the lowest positive numeric value. The clock source with the highest priority is selected as the root of the clock distribution tree by the NCDP algorithm. If more that one clock source is configured with with the same priority the NCDP algorithm uses the value cncNcdpStratum as a tiebreaker.")
_CncNcdpStratum_Type = CncStratum
_CncNcdpStratum_Object = MibTableColumn
cncNcdpStratum = _CncNcdpStratum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 3, 1, 1, 3),
    _CncNcdpStratum_Type()
)
cncNcdpStratum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cncNcdpStratum.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpStratum.setDescription("The stratum level associated with this clock source if configured as a source of network clock for NCDP. (See American National Standards Institute, ANSI T1.101, 'Synchronization Interface for Digital Networks' and Bell Communications Research, GR-436-CORE, 'Digital Network Synchronization Plan' for more detailed information regarding stratum.). If the value of this object is used as a tiebreaker by the NCDP protocol entity, the lower of the given values is the winner. If the values are the same, the value of cncNcdpPRSReference is used as a tiebreaker by the NCDP algorithm.")


class _CncNcdpPRSReference_Type(Integer32):
    """Custom type cncNcdpPRSReference based on Integer32"""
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


_CncNcdpPRSReference_Type.__name__ = "Integer32"
_CncNcdpPRSReference_Object = MibTableColumn
cncNcdpPRSReference = _CncNcdpPRSReference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 3, 1, 1, 4),
    _CncNcdpPRSReference_Type()
)
cncNcdpPRSReference.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cncNcdpPRSReference.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpPRSReference.setDescription("An value that identifies the primary reference source that the network clock available from this source is traceable to if configured as a source of network clock for NCDP. (See American National Standards Institute, ANSI T1.101, 'Synchronization Interface for Digital Networks' and Bell Communications Research, GR-436-CORE, 'Digital Network Synchronization Plan' for more detailed information regarding Primary Reference Sources.). If a source of network clock is an onboard oscillator local to the device it is 'internal' otherwise it is 'external'. If the value of this object is used as a tiebreaker by the NCDP algorithm,'external' wins over 'internal'. All 'external' sources of network clock are assumed to be traceable to the same PRS by the NCDP protocol entity.")
_CncNcdpSourceHealth_Type = CncHealth
_CncNcdpSourceHealth_Object = MibTableColumn
cncNcdpSourceHealth = _CncNcdpSourceHealth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 3, 1, 1, 5),
    _CncNcdpSourceHealth_Type()
)
cncNcdpSourceHealth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cncNcdpSourceHealth.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpSourceHealth.setDescription("The health of the clock source associated with this row.")
_CncNcdpRowStatus_Type = RowStatus
_CncNcdpRowStatus_Object = MibTableColumn
cncNcdpRowStatus = _CncNcdpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 3, 1, 1, 6),
    _CncNcdpRowStatus_Type()
)
cncNcdpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cncNcdpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpRowStatus.setDescription("The status of this conceptual row.")
_CncNcdp_ObjectIdentity = ObjectIdentity
cncNcdp = _CncNcdp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 4)
)
_CncNcdpAtmTable_Object = MibTable
cncNcdpAtmTable = _CncNcdpAtmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cncNcdpAtmTable.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpAtmTable.setDescription("A table containing the status of NCDP on the device's ATM interfaces.")
_CncNcdpAtmEntry_Object = MibTableRow
cncNcdpAtmEntry = _CncNcdpAtmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 4, 1, 1)
)
cncNcdpAtmEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cncNcdpAtmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpAtmEntry.setDescription("An entry in the cncNcdpAtm table containing the status of Ncdp on an ATM interface. A row in this table is created by the managed system and disappears when the associated physical entity disappears. When a row is created all of the row objects are instantiated.")
_CncNcdpEnable_Type = TruthValue
_CncNcdpEnable_Object = MibTableColumn
cncNcdpEnable = _CncNcdpEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 4, 1, 1, 1),
    _CncNcdpEnable_Type()
)
cncNcdpEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cncNcdpEnable.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpEnable.setDescription("An indication of whether NCDP is presently running on an interface. When NCDP is enabled for an interface, the interface is an active member of the clock distribution topology as seen by the NCDP protocol entity. After this object is instantiated by the agent the managed system initializes the value of this object to 'true' if it determines that the physical interface is an ATM Network-to-Network Interface (see ATM Forum Private Network-Network Interface Specification Version 1.0). In all other cases the managed system initializes the value of this object to 'false'.")


class _CncNcdpAdminWeight_Type(Integer32):
    """Custom type cncNcdpAdminWeight based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16777215),
    )


_CncNcdpAdminWeight_Type.__name__ = "Integer32"
_CncNcdpAdminWeight_Object = MibTableColumn
cncNcdpAdminWeight = _CncNcdpAdminWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 4, 1, 1, 2),
    _CncNcdpAdminWeight_Type()
)
cncNcdpAdminWeight.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cncNcdpAdminWeight.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpAdminWeight.setDescription("A weight metric used by the NCDP protocol entity and associated with a physical interface that supports synchronous clock recovery. When NCDP is enabled for the physical interface the value of this object is used by NCDP algorithms during tree computations. The lower the administrative weight, the more attractive the given link is to the NCDP algorithm. If the weight of a link is changed, it can cause the NCDP protocol entity to reconstruct the clock distribution tree.")


class _CncNcdpVpi_Type(Integer32):
    """Custom type cncNcdpVpi based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CncNcdpVpi_Type.__name__ = "Integer32"
_CncNcdpVpi_Object = MibTableColumn
cncNcdpVpi = _CncNcdpVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 4, 1, 1, 3),
    _CncNcdpVpi_Type()
)
cncNcdpVpi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cncNcdpVpi.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpVpi.setDescription("The VPI value of the VCC supporting the NCDP entity at this ATM interface. If the values of cncNcdpVpi and cncNcdpVci are both equal to zero then the NCDP entity is not supported at this ATM interface.")


class _CncNcdpVci_Type(Integer32):
    """Custom type cncNcdpVci based on Integer32"""
    defaultValue = 34

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CncNcdpVci_Type.__name__ = "Integer32"
_CncNcdpVci_Object = MibTableColumn
cncNcdpVci = _CncNcdpVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 4, 1, 1, 4),
    _CncNcdpVci_Type()
)
cncNcdpVci.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cncNcdpVci.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpVci.setDescription("The VCI value of the VCC supporting the NCDP entity at this ATM interface. If the values of cncNcdpVpi and cncNcdpVci are both equal to zero then the NCDP entity is not supported at this ATM interface.")
_CncNcdpHealth_Type = CncHealth
_CncNcdpHealth_Object = MibTableColumn
cncNcdpHealth = _CncNcdpHealth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 1, 4, 1, 1, 5),
    _CncNcdpHealth_Type()
)
cncNcdpHealth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cncNcdpHealth.setStatus("current")
if mibBuilder.loadTexts:
    cncNcdpHealth.setDescription("The health of the clock source associated with this row.")
_CiscoAtmNetworkClockNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoAtmNetworkClockNotificationPrefix = _CiscoAtmNetworkClockNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 2)
)
_CiscoAtmNetworkClockMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoAtmNetworkClockMIBNotifications = _CiscoAtmNetworkClockMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 2, 0)
)
_CiscoAtmNetworkClockConformance_ObjectIdentity = ObjectIdentity
ciscoAtmNetworkClockConformance = _CiscoAtmNetworkClockConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 3)
)
_CiscoAtmNetworkClockMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmNetworkClockMIBCompliances = _CiscoAtmNetworkClockMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 3, 1)
)
_CiscoAtmNetworkClockMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmNetworkClockMIBGroups = _CiscoAtmNetworkClockMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 3, 2)
)

# Managed Objects groups

cncGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 3, 2, 1)
)
cncGroup.setObjects(
      *(("CISCO-ATM-NETWORK-CLOCK-MIB", "cncDistributionMethod"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNotificationOnChange"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNodeStratum"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpMaxDiameter"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpMessageInterval"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpHoldTime"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncSourceChangeReason"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncSourceChangeTimeStamp"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncRootClockSource"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncManualSourceId"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncManualSourceHealth"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncManualRowStatus"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpBestClockSource"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpPriority"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpStratum"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpPRSReference"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpSourceHealth"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpRowStatus"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpEnable"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpAdminWeight"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpVpi"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpVci"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNcdpHealth"))
)
if mibBuilder.loadTexts:
    cncGroup.setStatus("current")
if mibBuilder.loadTexts:
    cncGroup.setDescription("The cnc group of objects providing for management of network clock distribution and NCDP entities.")


# Notification objects

cncNotifySourceChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 2, 0, 1)
)
cncNotifySourceChange.setObjects(
    ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncSourceChangeReason")
)
if mibBuilder.loadTexts:
    cncNotifySourceChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cncNotifySourceChange.setDescription("This notification indicates that the agent has detected a change in the device's root source of network clock. This notification is generated whenever there is a switchover from one clock source to another.")


# Notifications groups

cncNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 3, 2, 2)
)
cncNotificationGroup.setObjects(
    ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNotifySourceChange")
)
if mibBuilder.loadTexts:
    cncNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cncNotificationGroup.setDescription("Conformance group for cnc notifications.")


# Agent capabilities


# Module compliance

cncMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 121, 3, 1, 1)
)
cncMIBCompliance.setObjects(
      *(("CISCO-ATM-NETWORK-CLOCK-MIB", "cncGroup"),
        ("CISCO-ATM-NETWORK-CLOCK-MIB", "cncNotificationGroup"))
)
if mibBuilder.loadTexts:
    cncMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cncMIBCompliance.setDescription("The compliance statement for SNMPv2 entities which implement network clock distribution methods and NCDP.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-NETWORK-CLOCK-MIB",
    **{"CncStratum": CncStratum,
       "CncHealth": CncHealth,
       "ciscoAtmNetworkClockMIB": ciscoAtmNetworkClockMIB,
       "ciscoAtmNetworkClockMIBObjects": ciscoAtmNetworkClockMIBObjects,
       "cncGlobal": cncGlobal,
       "cncDistributionMethod": cncDistributionMethod,
       "cncNotificationOnChange": cncNotificationOnChange,
       "cncNodeStratum": cncNodeStratum,
       "cncNcdpMaxDiameter": cncNcdpMaxDiameter,
       "cncNcdpMessageInterval": cncNcdpMessageInterval,
       "cncNcdpHoldTime": cncNcdpHoldTime,
       "cncSourceChangeReason": cncSourceChangeReason,
       "cncSourceChangeTimeStamp": cncSourceChangeTimeStamp,
       "cncRootClockSource": cncRootClockSource,
       "cncManualSource": cncManualSource,
       "cncManualSourceTable": cncManualSourceTable,
       "cncManualSourceEntry": cncManualSourceEntry,
       "cncManualSourcePriority": cncManualSourcePriority,
       "cncManualSourceId": cncManualSourceId,
       "cncManualSourceHealth": cncManualSourceHealth,
       "cncManualRowStatus": cncManualRowStatus,
       "cncNcdpSource": cncNcdpSource,
       "cncNcdpSourceTable": cncNcdpSourceTable,
       "cncNcdpSourceEntry": cncNcdpSourceEntry,
       "cncNcdpBestClockSource": cncNcdpBestClockSource,
       "cncNcdpPriority": cncNcdpPriority,
       "cncNcdpStratum": cncNcdpStratum,
       "cncNcdpPRSReference": cncNcdpPRSReference,
       "cncNcdpSourceHealth": cncNcdpSourceHealth,
       "cncNcdpRowStatus": cncNcdpRowStatus,
       "cncNcdp": cncNcdp,
       "cncNcdpAtmTable": cncNcdpAtmTable,
       "cncNcdpAtmEntry": cncNcdpAtmEntry,
       "cncNcdpEnable": cncNcdpEnable,
       "cncNcdpAdminWeight": cncNcdpAdminWeight,
       "cncNcdpVpi": cncNcdpVpi,
       "cncNcdpVci": cncNcdpVci,
       "cncNcdpHealth": cncNcdpHealth,
       "ciscoAtmNetworkClockNotificationPrefix": ciscoAtmNetworkClockNotificationPrefix,
       "ciscoAtmNetworkClockMIBNotifications": ciscoAtmNetworkClockMIBNotifications,
       "cncNotifySourceChange": cncNotifySourceChange,
       "ciscoAtmNetworkClockConformance": ciscoAtmNetworkClockConformance,
       "ciscoAtmNetworkClockMIBCompliances": ciscoAtmNetworkClockMIBCompliances,
       "cncMIBCompliance": cncMIBCompliance,
       "ciscoAtmNetworkClockMIBGroups": ciscoAtmNetworkClockMIBGroups,
       "cncGroup": cncGroup,
       "cncNotificationGroup": cncNotificationGroup}
)
