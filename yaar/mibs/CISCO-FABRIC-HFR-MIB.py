# SNMP MIB module (CISCO-FABRIC-HFR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FABRIC-HFR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:17:21 2026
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

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

ciscoFabricHfrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257)
)
if mibBuilder.loadTexts:
    ciscoFabricHfrMIB.setRevisions(
        ("2009-04-14 00:00",
         "2006-01-01 00:00",
         "2003-06-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoFabricHfrMIB.setLastUpdated("200904140000Z")
if mibBuilder.loadTexts:
    ciscoFabricHfrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFabricHfrMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-fabric@cisco.com")
if mibBuilder.loadTexts:
    ciscoFabricHfrMIB.setDescription("Cisco Enhanced Benes fabric MIB module. This MIB module is used for managing/tracking the Ehanced Benes Fabric entities and/or fabric related configuration, state and statistics information. The fabric entities relationship is shown as follows: Acronyms and terms: RP - Routing processor. DRP - Distributed Route Processor. LC - Line card. SFE - switch fabric element. SFE port - the port of SFE contains a transmitter and/or receiver to transmit and/or receive data from backplane. fabric link - Fabric link. +-+ +-+ |T1+=====================================>+R| +-+ single fabric link +-+ A fabric link contains a transmitter T and receiver R. The transmitter T is in the source SFE port of the fabric link and the receiver R is in the destination SFE port of the fabric link. OIM - Optical Interface Module. fabric bundle - Fabric bundle is a cable that contains one or more fabric links for transferring data between fabric cards. +-+ +-+ |A+==================/====================+B| +-+ 1..N fabric links +-+ A fabric bundle cable contains 1 to N fabric links. One end of the fabric bundle cable is plugged into the fabric bundle port A of fabric card in Line card rack and the other end is plugged into the fabric bundle port B on a OIM of fabric rack for the high speed data transfer between fabric bundle port A and B. ingressq - a switch fabric element which queues/segments packets into cells and sends them into fabric. fabricq - a switch fabric element which resequences and reassembles cells from fabric into packets and forwarding them to the egress interface related hardware. fabric plane - Fabric plane is a path from a set of ingressqs in a RP/DRP or LC card to a set of fabricqs in other RP/DRP or LC cards for transferring data between RP, DRP, and LC cards.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CfhPlane(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique value, greater than zero, for each fabric plane in the managed system. It is recommended that values are assigned contiguously starting from 1."


class CfhBundle(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique value, greater than zero, for each fabric bundle in the managed system. It is recommended that values are assigned contiguously starting from 1."


class CfhAdminState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated value that provides an indication of the desired administrative state of a fabric entity. up - bring up the fabric entities. down - shut down the fabric entities."


class CfhScaledPercentage(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents scaled percentage values (i.e., percentage values multipled by a power of ten) for error ratio, resource availability/reliability/connectivity usage, etc. The UINTS clause associated with each object that use this textual convention as syntax will indicate the degree of precision up to industry standard five 9's (i.e., 99.999%) requirement."


# MIB Managed Objects in the order of their OIDs

_CfhMIBNotifications_ObjectIdentity = ObjectIdentity
cfhMIBNotifications = _CfhMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 0)
)
_CiscoFabricHfrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFabricHfrMIBObjects = _CiscoFabricHfrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1)
)
_CfhGeneral_ObjectIdentity = ObjectIdentity
cfhGeneral = _CfhGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 1)
)


class _CfhGenPlaneStateTrapEnable_Type(TruthValue):
    """Custom type cfhGenPlaneStateTrapEnable based on TruthValue"""
    defaultValue = 2


_CfhGenPlaneStateTrapEnable_Type.__name__ = "TruthValue"
_CfhGenPlaneStateTrapEnable_Object = MibScalar
cfhGenPlaneStateTrapEnable = _CfhGenPlaneStateTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 1, 1),
    _CfhGenPlaneStateTrapEnable_Type()
)
cfhGenPlaneStateTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfhGenPlaneStateTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    cfhGenPlaneStateTrapEnable.setDescription("This object indicates whether cfhPlaneStateNotification traps should be generated for fabric plane operational status change. If the value of this object is 'true', cfhPlaneStateNotification traps will be generated when a fabric plane operational status transition occurs.")


class _CfhGenBundleStateTrapEnable_Type(TruthValue):
    """Custom type cfhGenBundleStateTrapEnable based on TruthValue"""
    defaultValue = 2


_CfhGenBundleStateTrapEnable_Type.__name__ = "TruthValue"
_CfhGenBundleStateTrapEnable_Object = MibScalar
cfhGenBundleStateTrapEnable = _CfhGenBundleStateTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 1, 2),
    _CfhGenBundleStateTrapEnable_Type()
)
cfhGenBundleStateTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfhGenBundleStateTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    cfhGenBundleStateTrapEnable.setDescription("This object indicates whether cfhBundleStateNotification traps should be generated for fabric bundle operational status change. If the value of this object is 'true', cfhBundleStateNotification traps will be generated when the cfhBundleOperStatus state transition occurs.")


class _CfhGenBundleDownedLinkTrapEnable_Type(TruthValue):
    """Custom type cfhGenBundleDownedLinkTrapEnable based on TruthValue"""
    defaultValue = 2


_CfhGenBundleDownedLinkTrapEnable_Type.__name__ = "TruthValue"
_CfhGenBundleDownedLinkTrapEnable_Object = MibScalar
cfhGenBundleDownedLinkTrapEnable = _CfhGenBundleDownedLinkTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 1, 3),
    _CfhGenBundleDownedLinkTrapEnable_Type()
)
cfhGenBundleDownedLinkTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfhGenBundleDownedLinkTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    cfhGenBundleDownedLinkTrapEnable.setDescription("This object controls whether cfhBundleDownedLinkNotification traps should be generated for the downed fabric link in a specific fabric bundle. If the value of this object is 'true', the cfhBundleDownedLinkNotification traps will be generated when the number of downed links in fabric bundle has transitioned from 0 to 1 or from 1 to 0.")
_CfhPlane_ObjectIdentity = ObjectIdentity
cfhPlane = _CfhPlane_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2)
)
_CfhPlaneTable_Object = MibTable
cfhPlaneTable = _CfhPlaneTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cfhPlaneTable.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneTable.setDescription("This table containing information about fabric plane state and statistics in the managed system.")
_CfhPlaneEntry_Object = MibTableRow
cfhPlaneEntry = _CfhPlaneEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 1, 1)
)
cfhPlaneEntry.setIndexNames(
    (0, "CISCO-FABRIC-HFR-MIB", "cfhPlaneId"),
)
if mibBuilder.loadTexts:
    cfhPlaneEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneEntry.setDescription("The information regarding a single fabric plane. An entry of this table is created when the fabric plane related hardware is detected by fabric software in the managed system.")
_CfhPlaneId_Type = CfhPlane
_CfhPlaneId_Object = MibTableColumn
cfhPlaneId = _CfhPlaneId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 1, 1, 1),
    _CfhPlaneId_Type()
)
cfhPlaneId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfhPlaneId.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneId.setDescription("The fabric plane identifier. A unique value, greater than zero, for each fabric plane hardware that is detected by the fabric software in the managed system. It is recommended that values are assigned contiguously starting from 1. The value for each fabric plane ID must remain constant from one re-initialization of the entity's network management system to the next re-initialization.")
_CfhPlaneAdminStatus_Type = CfhAdminState
_CfhPlaneAdminStatus_Object = MibTableColumn
cfhPlaneAdminStatus = _CfhPlaneAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 1, 1, 2),
    _CfhPlaneAdminStatus_Type()
)
cfhPlaneAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfhPlaneAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneAdminStatus.setDescription("This object controls whether the fabric plane should be brought 'down' or 'up'.")


class _CfhPlaneOperStatus_Type(Integer32):
    """Custom type cfhPlaneOperStatus based on Integer32"""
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
        *(("up", 1),
          ("down", 2),
          ("mcastDown", 3),
          ("oos", 4))
    )


_CfhPlaneOperStatus_Type.__name__ = "Integer32"
_CfhPlaneOperStatus_Object = MibTableColumn
cfhPlaneOperStatus = _CfhPlaneOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 1, 1, 3),
    _CfhPlaneOperStatus_Type()
)
cfhPlaneOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneOperStatus.setDescription("This object indicates the current fabric plane operational status. up - The plane is fully 'up' (i.e., the plane can pass both unicast and multicast traffic). down - The plane is fully 'down' (i.e., th plane can't pass both unicast and multicast traffic). mcastDown - The multicast state of the plane is 'down' (i.e., unicast traffic can pass though the plane but multicast traffic can't). oos - The plane is out of service (i.e., online diag detects the fabric transport media has problem in the plane).")
_CfhPlaneTotalBundles_Type = Unsigned32
_CfhPlaneTotalBundles_Object = MibTableColumn
cfhPlaneTotalBundles = _CfhPlaneTotalBundles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 1, 1, 4),
    _CfhPlaneTotalBundles_Type()
)
cfhPlaneTotalBundles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneTotalBundles.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneTotalBundles.setDescription("The total number of fabric bundles in the fabric plane.")
_CfhPlaneDownedBundles_Type = Gauge32
_CfhPlaneDownedBundles_Object = MibTableColumn
cfhPlaneDownedBundles = _CfhPlaneDownedBundles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 1, 1, 5),
    _CfhPlaneDownedBundles_Type()
)
cfhPlaneDownedBundles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneDownedBundles.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneDownedBundles.setDescription("The current number of downed fabric bundles in the fabric plane.")
_CfhPlaneStatsTable_Object = MibTable
cfhPlaneStatsTable = _CfhPlaneStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cfhPlaneStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneStatsTable.setDescription("This table containing statistics information for the fabric planes in the managed system. Discontinuities in the value of all statistics counters in this table might occur if chassis removal or re-initialization occurs in a managed system. The value of cfhPlaneStatsCounterDiscTime is updated when the counter of fabric plane discontinuity occurs.")
_CfhPlaneStatsEntry_Object = MibTableRow
cfhPlaneStatsEntry = _CfhPlaneStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    cfhPlaneStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneStatsEntry.setDescription("The information regarding a single fabric plane related statistics.")
_CfhPlaneStatsRxDataCells_Type = Counter64
_CfhPlaneStatsRxDataCells_Object = MibTableColumn
cfhPlaneStatsRxDataCells = _CfhPlaneStatsRxDataCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 2, 1, 1),
    _CfhPlaneStatsRxDataCells_Type()
)
cfhPlaneStatsRxDataCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneStatsRxDataCells.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneStatsRxDataCells.setDescription("The accumulated number of data cells have been received by all link receivers for this plane.")
_CfhPlaneStatsTxDataCells_Type = Counter64
_CfhPlaneStatsTxDataCells_Object = MibTableColumn
cfhPlaneStatsTxDataCells = _CfhPlaneStatsTxDataCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 2, 1, 2),
    _CfhPlaneStatsTxDataCells_Type()
)
cfhPlaneStatsTxDataCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneStatsTxDataCells.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneStatsTxDataCells.setDescription("The accumulated number of data cells had been transmitted by all link transmitters for this plane.")
_CfhPlaneStatsRxCECells_Type = Counter32
_CfhPlaneStatsRxCECells_Object = MibTableColumn
cfhPlaneStatsRxCECells = _CfhPlaneStatsRxCECells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 2, 1, 3),
    _CfhPlaneStatsRxCECells_Type()
)
cfhPlaneStatsRxCECells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneStatsRxCECells.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneStatsRxCECells.setDescription("The accumulated number of correctable errored cells had been received by all link receivers for this plane.")
_CfhPlaneStatsRxUCECells_Type = Counter32
_CfhPlaneStatsRxUCECells_Object = MibTableColumn
cfhPlaneStatsRxUCECells = _CfhPlaneStatsRxUCECells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 2, 1, 4),
    _CfhPlaneStatsRxUCECells_Type()
)
cfhPlaneStatsRxUCECells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneStatsRxUCECells.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneStatsRxUCECells.setDescription("The accumulated number of uncorrectable errored cells had been received by all link receivers for this plane.")
_CfhPlaneStatsRxPECells_Type = Counter32
_CfhPlaneStatsRxPECells_Object = MibTableColumn
cfhPlaneStatsRxPECells = _CfhPlaneStatsRxPECells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 2, 1, 5),
    _CfhPlaneStatsRxPECells_Type()
)
cfhPlaneStatsRxPECells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneStatsRxPECells.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneStatsRxPECells.setDescription("The accumulated number of corrupted cells (e.g., parity error was detected in the cells) have been received by all fabric link receivers for this plane.")
_CfhPlaneStatsUnicastLostCells_Type = Counter32
_CfhPlaneStatsUnicastLostCells_Object = MibTableColumn
cfhPlaneStatsUnicastLostCells = _CfhPlaneStatsUnicastLostCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 2, 1, 6),
    _CfhPlaneStatsUnicastLostCells_Type()
)
cfhPlaneStatsUnicastLostCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneStatsUnicastLostCells.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneStatsUnicastLostCells.setDescription("The accumulated number of unicast cell loss for this plane. The lost cells are ones that had to be dropped because of queue overflow, or some such reason.")
_CfhPlaneStatsMulticastLostCells_Type = Counter32
_CfhPlaneStatsMulticastLostCells_Object = MibTableColumn
cfhPlaneStatsMulticastLostCells = _CfhPlaneStatsMulticastLostCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 2, 1, 7),
    _CfhPlaneStatsMulticastLostCells_Type()
)
cfhPlaneStatsMulticastLostCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneStatsMulticastLostCells.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneStatsMulticastLostCells.setDescription("The accumulated number of multicast cell loss for this plane. The lost cells are ones that had to be dropped because of queue overflow, or some such reason.")
_CfhPlaneStatsCounterDiscTime_Type = TimeStamp
_CfhPlaneStatsCounterDiscTime_Object = MibTableColumn
cfhPlaneStatsCounterDiscTime = _CfhPlaneStatsCounterDiscTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 2, 1, 8),
    _CfhPlaneStatsCounterDiscTime_Type()
)
cfhPlaneStatsCounterDiscTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhPlaneStatsCounterDiscTime.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneStatsCounterDiscTime.setDescription("The value of sysUpTime on the most recent occasion at which all of fabric plane's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CfhPlaneCapacityThreshold_Type = Unsigned32
_CfhPlaneCapacityThreshold_Object = MibScalar
cfhPlaneCapacityThreshold = _CfhPlaneCapacityThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 2, 3),
    _CfhPlaneCapacityThreshold_Type()
)
cfhPlaneCapacityThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfhPlaneCapacityThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneCapacityThreshold.setDescription("This object specifies the minimum required number of fabric planes whose cfhPlaneOperStatus value is 'up' in order for the system to be considered fully operational.")
_CfhBundle_ObjectIdentity = ObjectIdentity
cfhBundle = _CfhBundle_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3)
)
_CfhBundleTotal_Type = Unsigned32
_CfhBundleTotal_Object = MibScalar
cfhBundleTotal = _CfhBundleTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 1),
    _CfhBundleTotal_Type()
)
cfhBundleTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundleTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundleTotal.setDescription("The total number of fabric bundles in the managed system.")
_CfhBundleDowned_Type = Gauge32
_CfhBundleDowned_Object = MibScalar
cfhBundleDowned = _CfhBundleDowned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 2),
    _CfhBundleDowned_Type()
)
cfhBundleDowned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundleDowned.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundleDowned.setDescription("The current number of downed fabric bundles in the managed system.")
_CfhBundleTable_Object = MibTable
cfhBundleTable = _CfhBundleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cfhBundleTable.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundleTable.setDescription("This table containing information about fabric bundle state and statistics in the managed system.")
_CfhBundleEntry_Object = MibTableRow
cfhBundleEntry = _CfhBundleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1)
)
cfhBundleEntry.setIndexNames(
    (0, "CISCO-FABRIC-HFR-MIB", "cfhBundleId"),
)
if mibBuilder.loadTexts:
    cfhBundleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundleEntry.setDescription("The information regarding a single fabric bundle. An entry of this table is created when the fabric bundle related hardware is detected by fabric software in the managed system.")
_CfhBundleId_Type = CfhBundle
_CfhBundleId_Object = MibTableColumn
cfhBundleId = _CfhBundleId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1, 1),
    _CfhBundleId_Type()
)
cfhBundleId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfhBundleId.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundleId.setDescription("The fabric bundle identifier. A unique value, greater than zero, for each fabric bundle hardware that is detected by the fabric software in the managed system.")
_CfhBundleName_Type = SnmpAdminString
_CfhBundleName_Object = MibTableColumn
cfhBundleName = _CfhBundleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1, 2),
    _CfhBundleName_Type()
)
cfhBundleName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundleName.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundleName.setDescription("The textual name of the interface. The value of this object should be the name of the fabric bundle as assigned by the fabric software and should be suitable for use in commands entered at the device's `console' The bundle name is a location string with the following syntax <rack>/<slot>/<module>/<bundle port>. Where <rack> is line card rack, <slot> is the fabric card slot, <module> is fabric module and <bundle port> is the bundle connector on the fabric card ofnor OIM")
_CfhBundlePlane_Type = CfhPlane
_CfhBundlePlane_Object = MibTableColumn
cfhBundlePlane = _CfhBundlePlane_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1, 3),
    _CfhBundlePlane_Type()
)
cfhBundlePlane.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePlane.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePlane.setDescription("The fabric bundle associated fabric plane.")


class _CfhBundleOperStatus_Type(Integer32):
    """Custom type cfhBundleOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CfhBundleOperStatus_Type.__name__ = "Integer32"
_CfhBundleOperStatus_Object = MibTableColumn
cfhBundleOperStatus = _CfhBundleOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1, 4),
    _CfhBundleOperStatus_Type()
)
cfhBundleOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundleOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundleOperStatus.setDescription("This object indicates the current fabric bundle operational status.")
_CfhBundleTotalLinks_Type = Unsigned32
_CfhBundleTotalLinks_Object = MibTableColumn
cfhBundleTotalLinks = _CfhBundleTotalLinks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1, 5),
    _CfhBundleTotalLinks_Type()
)
cfhBundleTotalLinks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundleTotalLinks.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundleTotalLinks.setDescription("The total fabric links in the fabric bundle.")
_CfhBundleDownedLinks_Type = Gauge32
_CfhBundleDownedLinks_Object = MibTableColumn
cfhBundleDownedLinks = _CfhBundleDownedLinks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1, 6),
    _CfhBundleDownedLinks_Type()
)
cfhBundleDownedLinks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundleDownedLinks.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundleDownedLinks.setDescription("The current number of downed fabric links in the fabric bundle.")
_CfhBundlePortLCRCardIndex_Type = PhysicalIndex
_CfhBundlePortLCRCardIndex_Object = MibTableColumn
cfhBundlePortLCRCardIndex = _CfhBundlePortLCRCardIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1, 7),
    _CfhBundlePortLCRCardIndex_Type()
)
cfhBundlePortLCRCardIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortLCRCardIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortLCRCardIndex.setDescription("The physical entity index of fabric card in the line card rack for the line card rack bundle port of the fabric bundle.")
_CfhBundlePortLCRId_Type = Unsigned32
_CfhBundlePortLCRId_Object = MibTableColumn
cfhBundlePortLCRId = _CfhBundlePortLCRId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1, 8),
    _CfhBundlePortLCRId_Type()
)
cfhBundlePortLCRId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortLCRId.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortLCRId.setDescription("The fabric bundle port identifier of the physical fabric bundle port that is on the cfhBundlePortLCRCardIndex associated fabric card.")
_CfhBundlePortSecondCardIndex_Type = PhysicalIndex
_CfhBundlePortSecondCardIndex_Object = MibTableColumn
cfhBundlePortSecondCardIndex = _CfhBundlePortSecondCardIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1, 9),
    _CfhBundlePortSecondCardIndex_Type()
)
cfhBundlePortSecondCardIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortSecondCardIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortSecondCardIndex.setDescription("The physical entity index of OIM in the fabric rack or fabric card in line card rack (only apply to a two line card racks system) for the second bundle port of the fabric bundle.")
_CfhBundlePortSecondId_Type = Unsigned32
_CfhBundlePortSecondId_Object = MibTableColumn
cfhBundlePortSecondId = _CfhBundlePortSecondId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 3, 3, 1, 10),
    _CfhBundlePortSecondId_Type()
)
cfhBundlePortSecondId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortSecondId.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortSecondId.setDescription("The second fabric bundle port id of the physical fabric bundle port that is on the cfhBundlePort2CardIndex associated fabric card.")
_CfhBundlePort_ObjectIdentity = ObjectIdentity
cfhBundlePort = _CfhBundlePort_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4)
)
_CfhBundlePortTotalNumber_Type = Unsigned32
_CfhBundlePortTotalNumber_Object = MibScalar
cfhBundlePortTotalNumber = _CfhBundlePortTotalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 1),
    _CfhBundlePortTotalNumber_Type()
)
cfhBundlePortTotalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortTotalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortTotalNumber.setDescription("The total number of fabric bundle ports in the managed system.")
_CfhBundlePortTable_Object = MibTable
cfhBundlePortTable = _CfhBundlePortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cfhBundlePortTable.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortTable.setDescription("This table contains one row per fabric bundle port that contains the port state and the aggregation information of traffic and error statistics. The total number of fabric bundle ports is given by the value of cdfhBundlePortNumber.")
_CfhBundlePortEntry_Object = MibTableRow
cfhBundlePortEntry = _CfhBundlePortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 2, 1)
)
cfhBundlePortEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-FABRIC-HFR-MIB", "cfhBundlePortId"),
)
if mibBuilder.loadTexts:
    cfhBundlePortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortEntry.setDescription("The information regarding a fabric bundle port. An entry of this table is created when a fabric bundle port is detected by the fabric software. The entry is removed when the fabric bundle port associated card is removed.")


class _CfhBundlePortId_Type(Unsigned32):
    """Custom type cfhBundlePortId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CfhBundlePortId_Type.__name__ = "Unsigned32"
_CfhBundlePortId_Object = MibTableColumn
cfhBundlePortId = _CfhBundlePortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 2, 1, 1),
    _CfhBundlePortId_Type()
)
cfhBundlePortId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfhBundlePortId.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortId.setDescription("A unique value, greater than zero, for each fabric bundle port on a fabric card or OIM.")
_CfhBundlePortAdminState_Type = CfhAdminState
_CfhBundlePortAdminState_Object = MibTableColumn
cfhBundlePortAdminState = _CfhBundlePortAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 2, 1, 3),
    _CfhBundlePortAdminState_Type()
)
cfhBundlePortAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfhBundlePortAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortAdminState.setDescription("The object controls whether the fabric bundle port should be brought 'up' or shut 'down' administratively. up - bring up all fabric link transmitters and/or receivers of the fabric bundle port. down - shut down all fabric link transmitters and/or receivers of the fabric bundle port.")


class _CfhBundlePortOperState_Type(Integer32):
    """Custom type cfhBundlePortOperState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("up", 2),
          ("down", 3))
    )


_CfhBundlePortOperState_Type.__name__ = "Integer32"
_CfhBundlePortOperState_Object = MibTableColumn
cfhBundlePortOperState = _CfhBundlePortOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 2, 1, 4),
    _CfhBundlePortOperState_Type()
)
cfhBundlePortOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortOperState.setDescription("The object indicates the operational state of the fabric bundle port. unknown - the bundle port state is unknown or in the transition between 'up' and 'down' state. up - bundle port operates normally down - bundle port was downed due to error condition or administratively shutdown.")
_CfhBundlePortGrpId_Type = CfhBundle
_CfhBundlePortGrpId_Object = MibTableColumn
cfhBundlePortGrpId = _CfhBundlePortGrpId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 2, 1, 5),
    _CfhBundlePortGrpId_Type()
)
cfhBundlePortGrpId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortGrpId.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortGrpId.setDescription("The identifier of a fabric bundle that is associated to this fabric bundle port.")
_CfhBundlePortStatsTable_Object = MibTable
cfhBundlePortStatsTable = _CfhBundlePortStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cfhBundlePortStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortStatsTable.setDescription("This table contains the traffic and error statistics for fabric bundle ports.")
_CfhBundlePortStatsEntry_Object = MibTableRow
cfhBundlePortStatsEntry = _CfhBundlePortStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 3, 1)
)
if mibBuilder.loadTexts:
    cfhBundlePortStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortStatsEntry.setDescription("The information regarding a fabric bundle port statistics.")
_CfhBundlePortStatsRxDataCells_Type = Counter64
_CfhBundlePortStatsRxDataCells_Object = MibTableColumn
cfhBundlePortStatsRxDataCells = _CfhBundlePortStatsRxDataCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 3, 1, 1),
    _CfhBundlePortStatsRxDataCells_Type()
)
cfhBundlePortStatsRxDataCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortStatsRxDataCells.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortStatsRxDataCells.setDescription("The accumulated number of data cells have been received by all link receivers for this port.")
_CfhBundlePortStatsTxDataCells_Type = Counter64
_CfhBundlePortStatsTxDataCells_Object = MibTableColumn
cfhBundlePortStatsTxDataCells = _CfhBundlePortStatsTxDataCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 3, 1, 2),
    _CfhBundlePortStatsTxDataCells_Type()
)
cfhBundlePortStatsTxDataCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortStatsTxDataCells.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortStatsTxDataCells.setDescription("The accumulated number of data cells had been transmitted by all link transmitters for this port.")
_CfhBundlePortStatsRxCECells_Type = Counter32
_CfhBundlePortStatsRxCECells_Object = MibTableColumn
cfhBundlePortStatsRxCECells = _CfhBundlePortStatsRxCECells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 3, 1, 3),
    _CfhBundlePortStatsRxCECells_Type()
)
cfhBundlePortStatsRxCECells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortStatsRxCECells.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortStatsRxCECells.setDescription("The accumulated number of correctable errored cells had been received by all link receivers for this port.")
_CfhBundlePortStatsRxUCECells_Type = Counter32
_CfhBundlePortStatsRxUCECells_Object = MibTableColumn
cfhBundlePortStatsRxUCECells = _CfhBundlePortStatsRxUCECells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 3, 1, 4),
    _CfhBundlePortStatsRxUCECells_Type()
)
cfhBundlePortStatsRxUCECells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortStatsRxUCECells.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortStatsRxUCECells.setDescription("The accumulated number of uncorrectable errored cells had been received by all link receivers for this port.")
_CfhBundlePortStatsRxPECells_Type = Counter32
_CfhBundlePortStatsRxPECells_Object = MibTableColumn
cfhBundlePortStatsRxPECells = _CfhBundlePortStatsRxPECells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 3, 1, 5),
    _CfhBundlePortStatsRxPECells_Type()
)
cfhBundlePortStatsRxPECells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortStatsRxPECells.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortStatsRxPECells.setDescription("The accumulated number of corrupted cells (e.g., parity error was detected in the cells) have been received by all link receivers for this port.")
_CfhBundlePortStatsHighRxCECells_Type = Gauge32
_CfhBundlePortStatsHighRxCECells_Object = MibTableColumn
cfhBundlePortStatsHighRxCECells = _CfhBundlePortStatsHighRxCECells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 3, 1, 6),
    _CfhBundlePortStatsHighRxCECells_Type()
)
cfhBundlePortStatsHighRxCECells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortStatsHighRxCECells.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortStatsHighRxCECells.setDescription("The highest accumulated number of correctable errored cells that has been received on any single link in the port.")
_CfhBundlePortStatsHighRxUCECells_Type = Gauge32
_CfhBundlePortStatsHighRxUCECells_Object = MibTableColumn
cfhBundlePortStatsHighRxUCECells = _CfhBundlePortStatsHighRxUCECells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 3, 1, 7),
    _CfhBundlePortStatsHighRxUCECells_Type()
)
cfhBundlePortStatsHighRxUCECells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortStatsHighRxUCECells.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortStatsHighRxUCECells.setDescription("The highest accumulated number of uncorrectable errored cells that has been received on any single link in the port.")
_CfhBundlePortStatsHighRxPECells_Type = Gauge32
_CfhBundlePortStatsHighRxPECells_Object = MibTableColumn
cfhBundlePortStatsHighRxPECells = _CfhBundlePortStatsHighRxPECells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 4, 3, 1, 8),
    _CfhBundlePortStatsHighRxPECells_Type()
)
cfhBundlePortStatsHighRxPECells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhBundlePortStatsHighRxPECells.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortStatsHighRxPECells.setDescription("The highest accumulated number of corrupted cells (e.g., parity error was detected in the cells) that has been received on any single link in the port.")
_CfhCard_ObjectIdentity = ObjectIdentity
cfhCard = _CfhCard_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 5)
)
_CfhCardTable_Object = MibTable
cfhCardTable = _CfhCardTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cfhCardTable.setStatus("current")
if mibBuilder.loadTexts:
    cfhCardTable.setDescription("This table contains a list of fabric connection capable cards for tracking fabric related status, usage and statistics in the system.")
_CfhCardEntry_Object = MibTableRow
cfhCardEntry = _CfhCardEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 5, 1, 1)
)
cfhCardEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cfhCardEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfhCardEntry.setDescription("The information regarding a fabric inuse state and statistics. An entry of this table is created when a fabric connection capable card is detected in the system. The entry of this table is deleted when the card is removed from the managed system.")
_CfhCardFabInUse_Type = TruthValue
_CfhCardFabInUse_Object = MibTableColumn
cfhCardFabInUse = _CfhCardFabInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 5, 1, 1, 1),
    _CfhCardFabInUse_Type()
)
cfhCardFabInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhCardFabInUse.setStatus("current")
if mibBuilder.loadTexts:
    cfhCardFabInUse.setDescription("This object indicates if the fabric is in use by the card (i.e., the card can sustain the fabric control traffic via one or more fabric planes of the card). If the value of this object is 'true', then the fabric is in use by the card, otherwise it is not.")
_CfhCardFabUsage_Type = CfhScaledPercentage
_CfhCardFabUsage_Object = MibTableColumn
cfhCardFabUsage = _CfhCardFabUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 5, 1, 1, 2),
    _CfhCardFabUsage_Type()
)
cfhCardFabUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhCardFabUsage.setStatus("current")
if mibBuilder.loadTexts:
    cfhCardFabUsage.setUnits("thousandths of a percent")
if mibBuilder.loadTexts:
    cfhCardFabUsage.setDescription("The scaled percentage of elapsed time that the fabric has been in use by the card (has sustained fabric control traffic to the fabric) over the time interval since the last 'discontinuity' in its measurement time. That is, the interval is restarted whenever the value of cfhCardFabInUseDiscTime is changed.")
_CfhCardFabInUseDiscTime_Type = TimeStamp
_CfhCardFabInUseDiscTime_Object = MibTableColumn
cfhCardFabInUseDiscTime = _CfhCardFabInUseDiscTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 5, 1, 1, 3),
    _CfhCardFabInUseDiscTime_Type()
)
cfhCardFabInUseDiscTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhCardFabInUseDiscTime.setStatus("current")
if mibBuilder.loadTexts:
    cfhCardFabInUseDiscTime.setDescription("The value of sysUpTime on the most recent occasion at which the cfhCardFabUsage (fabric inuse usage) suffered a discontinuity in its measurement. If no such discontinuity has occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CfhCardPlaneTable_Object = MibTable
cfhCardPlaneTable = _CfhCardPlaneTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cfhCardPlaneTable.setStatus("current")
if mibBuilder.loadTexts:
    cfhCardPlaneTable.setDescription("This table contains the connectivity information of a card to a fabric plane in a system.")
_CfhCardPlaneEntry_Object = MibTableRow
cfhCardPlaneEntry = _CfhCardPlaneEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 5, 2, 1)
)
cfhCardPlaneEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-FABRIC-HFR-MIB", "cfhPlaneId"),
)
if mibBuilder.loadTexts:
    cfhCardPlaneEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfhCardPlaneEntry.setDescription("The information regarding the connectivity of a card to a fabric plane. An entry of this table is created when the card associated fabric plane is detected by the fabric software. The entry of this table is deleted when the card is removed from the managed system.")
_CfhCardPlaneTxConnectivity_Type = TruthValue
_CfhCardPlaneTxConnectivity_Object = MibTableColumn
cfhCardPlaneTxConnectivity = _CfhCardPlaneTxConnectivity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 5, 2, 1, 1),
    _CfhCardPlaneTxConnectivity_Type()
)
cfhCardPlaneTxConnectivity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhCardPlaneTxConnectivity.setStatus("current")
if mibBuilder.loadTexts:
    cfhCardPlaneTxConnectivity.setDescription("This object indicates if a card can transmit data via a fabric plane on the card. If the value of this object is 'true', the card can transmit data via the fabric plane; otherwise it is not.")
_CfhCardPlaneRxConnectivity_Type = TruthValue
_CfhCardPlaneRxConnectivity_Object = MibTableColumn
cfhCardPlaneRxConnectivity = _CfhCardPlaneRxConnectivity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 1, 5, 2, 1, 2),
    _CfhCardPlaneRxConnectivity_Type()
)
cfhCardPlaneRxConnectivity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfhCardPlaneRxConnectivity.setStatus("current")
if mibBuilder.loadTexts:
    cfhCardPlaneRxConnectivity.setDescription("This object indicates if a card can receive data via a fabric plane on the card. If the value of this object is 'true', the card can transfer data via the fabric plane; otherwise it is not.")
_CfhMIBConformance_ObjectIdentity = ObjectIdentity
cfhMIBConformance = _CfhMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3)
)
_CfhMIBCompliances_ObjectIdentity = ObjectIdentity
cfhMIBCompliances = _CfhMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 1)
)
_CfhMIBGroups_ObjectIdentity = ObjectIdentity
cfhMIBGroups = _CfhMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 2)
)
cfhPlaneEntry.registerAugmentions(
    ("CISCO-FABRIC-HFR-MIB",
     "cfhPlaneStatsEntry")
)
cfhPlaneStatsEntry.setIndexNames(*cfhPlaneEntry.getIndexNames())
cfhBundlePortEntry.registerAugmentions(
    ("CISCO-FABRIC-HFR-MIB",
     "cfhBundlePortStatsEntry")
)
cfhBundlePortStatsEntry.setIndexNames(*cfhBundlePortEntry.getIndexNames())

# Managed Objects groups

cfhGenInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 2, 1)
)
cfhGenInfoGroup.setObjects(
      *(("CISCO-FABRIC-HFR-MIB", "cfhGenPlaneStateTrapEnable"),
        ("CISCO-FABRIC-HFR-MIB", "cfhGenBundleStateTrapEnable"),
        ("CISCO-FABRIC-HFR-MIB", "cfhGenBundleDownedLinkTrapEnable"))
)
if mibBuilder.loadTexts:
    cfhGenInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfhGenInfoGroup.setDescription("A collection of objects providing the general Enhanced Benes fabric related configuration and statistics capability.")

cfhPlaneGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 2, 2)
)
cfhPlaneGroup.setObjects(
      *(("CISCO-FABRIC-HFR-MIB", "cfhPlaneAdminStatus"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneOperStatus"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneTotalBundles"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneDownedBundles"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneStatsRxDataCells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneStatsTxDataCells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneStatsRxCECells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneStatsRxUCECells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneStatsRxPECells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneStatsUnicastLostCells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneStatsMulticastLostCells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneStatsCounterDiscTime"))
)
if mibBuilder.loadTexts:
    cfhPlaneGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfhPlaneGroup.setDescription("A collection of objects providing the fabric plane statistics information.")

cfhBundleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 2, 3)
)
cfhBundleGroup.setObjects(
      *(("CISCO-FABRIC-HFR-MIB", "cfhBundleTotal"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleDowned"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleName"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePlane"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleOperStatus"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleTotalLinks"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleDownedLinks"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortLCRCardIndex"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortLCRId"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortSecondCardIndex"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortSecondId"))
)
if mibBuilder.loadTexts:
    cfhBundleGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundleGroup.setDescription("A collection of objects providing the fabric bundle state and statistics information.")

cfhBundlePortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 2, 4)
)
cfhBundlePortGroup.setObjects(
      *(("CISCO-FABRIC-HFR-MIB", "cfhBundlePortTotalNumber"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortAdminState"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortOperState"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortGrpId"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortStatsRxDataCells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortStatsTxDataCells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortStatsRxCECells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortStatsRxUCECells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortStatsRxPECells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortStatsHighRxCECells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortStatsHighRxUCECells"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortStatsHighRxPECells"))
)
if mibBuilder.loadTexts:
    cfhBundlePortGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfhBundlePortGroup.setDescription("A collection of objects providing the fabric bundle Port state and statistics information.")

cfhCardGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 2, 5)
)
cfhCardGroup.setObjects(
      *(("CISCO-FABRIC-HFR-MIB", "cfhCardFabInUse"),
        ("CISCO-FABRIC-HFR-MIB", "cfhCardFabUsage"),
        ("CISCO-FABRIC-HFR-MIB", "cfhCardFabInUseDiscTime"),
        ("CISCO-FABRIC-HFR-MIB", "cfhCardPlaneTxConnectivity"),
        ("CISCO-FABRIC-HFR-MIB", "cfhCardPlaneRxConnectivity"))
)
if mibBuilder.loadTexts:
    cfhCardGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfhCardGroup.setDescription("A collection of objects providing the fabric connectivity management information.")

cfhFabricCapacityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 2, 7)
)
cfhFabricCapacityGroup.setObjects(
    ("CISCO-FABRIC-HFR-MIB", "cfhPlaneCapacityThreshold")
)
if mibBuilder.loadTexts:
    cfhFabricCapacityGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfhFabricCapacityGroup.setDescription("A collection of objects providing the fabric capacity management information.")


# Notification objects

cfhPlaneStateNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 0, 1)
)
cfhPlaneStateNotification.setObjects(
    ("CISCO-FABRIC-HFR-MIB", "cfhPlaneOperStatus")
)
if mibBuilder.loadTexts:
    cfhPlaneStateNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfhPlaneStateNotification.setDescription("Fabric plane operational state change notification. This notification is sent when the fabric plane operational state transition occurs.")

cfhBundleStateNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 0, 2)
)
cfhBundleStateNotification.setObjects(
      *(("CISCO-FABRIC-HFR-MIB", "cfhBundleOperStatus"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePlane"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleName"))
)
if mibBuilder.loadTexts:
    cfhBundleStateNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfhBundleStateNotification.setDescription("Fabric bundle operational state change notification. This notification is sent when the cfhBundleOperStatus state transition occurs.")

cfhBundleDownedLinkNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 0, 3)
)
cfhBundleDownedLinkNotification.setObjects(
      *(("CISCO-FABRIC-HFR-MIB", "cfhBundleOperStatus"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePlane"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleDownedLinks"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleName"))
)
if mibBuilder.loadTexts:
    cfhBundleDownedLinkNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfhBundleDownedLinkNotification.setDescription("Fabric bundle link notification. This notification is sent if the value of cfhBundleOperStatus is 'up' and the value of cfhBundleDownedLinks is changed from 0 to nonzero or from non-zero to zero.")


# Notifications groups

cfhNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 2, 6)
)
cfhNotificationsGroup.setObjects(
      *(("CISCO-FABRIC-HFR-MIB", "cfhPlaneStateNotification"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleStateNotification"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleDownedLinkNotification"))
)
if mibBuilder.loadTexts:
    cfhNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfhNotificationsGroup.setDescription("The notifications of ciscoFabricHfrMIB that are required to implement.")


# Agent capabilities


# Module compliance

cfhMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 1, 1)
)
cfhMIBCompliance.setObjects(
      *(("CISCO-FABRIC-HFR-MIB", "cfhGenInfoGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhCardGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cfhMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cfhMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-FABRIC-HFR-MIB")

cfhMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 257, 3, 1, 2)
)
cfhMIBCompliance1.setObjects(
      *(("CISCO-FABRIC-HFR-MIB", "cfhGenInfoGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhPlaneGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundleGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhBundlePortGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhCardGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhNotificationsGroup"),
        ("CISCO-FABRIC-HFR-MIB", "cfhFabricCapacityGroup"))
)
if mibBuilder.loadTexts:
    cfhMIBCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfhMIBCompliance1.setDescription("The compliance statement for entities which implement the CISCO-FABRIC-HFR-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FABRIC-HFR-MIB",
    **{"CfhPlane": CfhPlane,
       "CfhBundle": CfhBundle,
       "CfhAdminState": CfhAdminState,
       "CfhScaledPercentage": CfhScaledPercentage,
       "ciscoFabricHfrMIB": ciscoFabricHfrMIB,
       "cfhMIBNotifications": cfhMIBNotifications,
       "cfhPlaneStateNotification": cfhPlaneStateNotification,
       "cfhBundleStateNotification": cfhBundleStateNotification,
       "cfhBundleDownedLinkNotification": cfhBundleDownedLinkNotification,
       "ciscoFabricHfrMIBObjects": ciscoFabricHfrMIBObjects,
       "cfhGeneral": cfhGeneral,
       "cfhGenPlaneStateTrapEnable": cfhGenPlaneStateTrapEnable,
       "cfhGenBundleStateTrapEnable": cfhGenBundleStateTrapEnable,
       "cfhGenBundleDownedLinkTrapEnable": cfhGenBundleDownedLinkTrapEnable,
       "cfhPlane": cfhPlane,
       "cfhPlaneTable": cfhPlaneTable,
       "cfhPlaneEntry": cfhPlaneEntry,
       "cfhPlaneId": cfhPlaneId,
       "cfhPlaneAdminStatus": cfhPlaneAdminStatus,
       "cfhPlaneOperStatus": cfhPlaneOperStatus,
       "cfhPlaneTotalBundles": cfhPlaneTotalBundles,
       "cfhPlaneDownedBundles": cfhPlaneDownedBundles,
       "cfhPlaneStatsTable": cfhPlaneStatsTable,
       "cfhPlaneStatsEntry": cfhPlaneStatsEntry,
       "cfhPlaneStatsRxDataCells": cfhPlaneStatsRxDataCells,
       "cfhPlaneStatsTxDataCells": cfhPlaneStatsTxDataCells,
       "cfhPlaneStatsRxCECells": cfhPlaneStatsRxCECells,
       "cfhPlaneStatsRxUCECells": cfhPlaneStatsRxUCECells,
       "cfhPlaneStatsRxPECells": cfhPlaneStatsRxPECells,
       "cfhPlaneStatsUnicastLostCells": cfhPlaneStatsUnicastLostCells,
       "cfhPlaneStatsMulticastLostCells": cfhPlaneStatsMulticastLostCells,
       "cfhPlaneStatsCounterDiscTime": cfhPlaneStatsCounterDiscTime,
       "cfhPlaneCapacityThreshold": cfhPlaneCapacityThreshold,
       "cfhBundle": cfhBundle,
       "cfhBundleTotal": cfhBundleTotal,
       "cfhBundleDowned": cfhBundleDowned,
       "cfhBundleTable": cfhBundleTable,
       "cfhBundleEntry": cfhBundleEntry,
       "cfhBundleId": cfhBundleId,
       "cfhBundleName": cfhBundleName,
       "cfhBundlePlane": cfhBundlePlane,
       "cfhBundleOperStatus": cfhBundleOperStatus,
       "cfhBundleTotalLinks": cfhBundleTotalLinks,
       "cfhBundleDownedLinks": cfhBundleDownedLinks,
       "cfhBundlePortLCRCardIndex": cfhBundlePortLCRCardIndex,
       "cfhBundlePortLCRId": cfhBundlePortLCRId,
       "cfhBundlePortSecondCardIndex": cfhBundlePortSecondCardIndex,
       "cfhBundlePortSecondId": cfhBundlePortSecondId,
       "cfhBundlePort": cfhBundlePort,
       "cfhBundlePortTotalNumber": cfhBundlePortTotalNumber,
       "cfhBundlePortTable": cfhBundlePortTable,
       "cfhBundlePortEntry": cfhBundlePortEntry,
       "cfhBundlePortId": cfhBundlePortId,
       "cfhBundlePortAdminState": cfhBundlePortAdminState,
       "cfhBundlePortOperState": cfhBundlePortOperState,
       "cfhBundlePortGrpId": cfhBundlePortGrpId,
       "cfhBundlePortStatsTable": cfhBundlePortStatsTable,
       "cfhBundlePortStatsEntry": cfhBundlePortStatsEntry,
       "cfhBundlePortStatsRxDataCells": cfhBundlePortStatsRxDataCells,
       "cfhBundlePortStatsTxDataCells": cfhBundlePortStatsTxDataCells,
       "cfhBundlePortStatsRxCECells": cfhBundlePortStatsRxCECells,
       "cfhBundlePortStatsRxUCECells": cfhBundlePortStatsRxUCECells,
       "cfhBundlePortStatsRxPECells": cfhBundlePortStatsRxPECells,
       "cfhBundlePortStatsHighRxCECells": cfhBundlePortStatsHighRxCECells,
       "cfhBundlePortStatsHighRxUCECells": cfhBundlePortStatsHighRxUCECells,
       "cfhBundlePortStatsHighRxPECells": cfhBundlePortStatsHighRxPECells,
       "cfhCard": cfhCard,
       "cfhCardTable": cfhCardTable,
       "cfhCardEntry": cfhCardEntry,
       "cfhCardFabInUse": cfhCardFabInUse,
       "cfhCardFabUsage": cfhCardFabUsage,
       "cfhCardFabInUseDiscTime": cfhCardFabInUseDiscTime,
       "cfhCardPlaneTable": cfhCardPlaneTable,
       "cfhCardPlaneEntry": cfhCardPlaneEntry,
       "cfhCardPlaneTxConnectivity": cfhCardPlaneTxConnectivity,
       "cfhCardPlaneRxConnectivity": cfhCardPlaneRxConnectivity,
       "cfhMIBConformance": cfhMIBConformance,
       "cfhMIBCompliances": cfhMIBCompliances,
       "cfhMIBCompliance": cfhMIBCompliance,
       "cfhMIBCompliance1": cfhMIBCompliance1,
       "cfhMIBGroups": cfhMIBGroups,
       "cfhGenInfoGroup": cfhGenInfoGroup,
       "cfhPlaneGroup": cfhPlaneGroup,
       "cfhBundleGroup": cfhBundleGroup,
       "cfhBundlePortGroup": cfhBundlePortGroup,
       "cfhCardGroup": cfhCardGroup,
       "cfhNotificationsGroup": cfhNotificationsGroup,
       "cfhFabricCapacityGroup": cfhFabricCapacityGroup}
)
