# SNMP MIB module (CISCO-PNNI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PNNI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:56:34 2026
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

(pnniIfEntry,
 pnniNodeEntry,
 pnniRouteAddrEntry) = mibBuilder.importSymbols(
    "PNNI-MIB",
    "pnniIfEntry",
    "pnniNodeEntry",
    "pnniRouteAddrEntry")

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

ciscoPnniMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 65)
)
if mibBuilder.loadTexts:
    ciscoPnniMIB.setRevisions(
        ("1996-10-28 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoPnniMIB.setLastUpdated("9610280000Z")
if mibBuilder.loadTexts:
    ciscoPnniMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPnniMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoPnniMIB.setDescription("The MIB module for managing Cisco specific extensions to the ATM Forum PNNI MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



class E164Address(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
    )

    if mibBuilder.loadTexts:
        description = "A native E.164 address, encoded in BCD format. An address of length zero indicates that no address is specified."


# MIB Managed Objects in the order of their OIDs

_CiscoPnniMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPnniMIBObjects = _CiscoPnniMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1)
)
_CiscoPnniBase_ObjectIdentity = ObjectIdentity
ciscoPnniBase = _CiscoPnniBase_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 1)
)


class _CiscoPnniBackgroundRoutes_Type(TruthValue):
    """Custom type ciscoPnniBackgroundRoutes based on TruthValue"""
    defaultValue = 2


_CiscoPnniBackgroundRoutes_Type.__name__ = "TruthValue"
_CiscoPnniBackgroundRoutes_Object = MibScalar
ciscoPnniBackgroundRoutes = _CiscoPnniBackgroundRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 1, 1),
    _CiscoPnniBackgroundRoutes_Type()
)
ciscoPnniBackgroundRoutes.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniBackgroundRoutes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniBackgroundRoutes.setDescription("Specifies whether background route computation is enabled on this switching system. In this mode, multiple background trees are precomputed for several service categories and QoS metrics. If no route is found in the background trees that satisfies the QoS requirements of a particular setup request, route selection reverts to on-demand computation. When the value of this object is `false', only on-demand route computation is used (i.e., a separate route computation is performed for each SETUP or ADD PARTY message received over a UNI or IISP interface, or for which this node is a PNNI entry border node). It is recommended that background route computation be enabled in large networks, due to better scalability in terms of processing requirements.")


class _CiscoPnniBackgroundPollInterval_Type(Integer32):
    """Custom type ciscoPnniBackgroundPollInterval based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CiscoPnniBackgroundPollInterval_Type.__name__ = "Integer32"
_CiscoPnniBackgroundPollInterval_Object = MibScalar
ciscoPnniBackgroundPollInterval = _CiscoPnniBackgroundPollInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 1, 2),
    _CiscoPnniBackgroundPollInterval_Type()
)
ciscoPnniBackgroundPollInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniBackgroundPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniBackgroundPollInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ciscoPnniBackgroundPollInterval.setDescription("Specifies how often the switching system polls for a significant change that triggers new computation of the background routes. Increasing the value of this object causes the switching system to throttle background route computation.")


class _CiscoPnniBackgroundInsignificantThreshold_Type(Integer32):
    """Custom type ciscoPnniBackgroundInsignificantThreshold based on Integer32"""
    defaultValue = 32

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CiscoPnniBackgroundInsignificantThreshold_Type.__name__ = "Integer32"
_CiscoPnniBackgroundInsignificantThreshold_Object = MibScalar
ciscoPnniBackgroundInsignificantThreshold = _CiscoPnniBackgroundInsignificantThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 1, 3),
    _CiscoPnniBackgroundInsignificantThreshold_Type()
)
ciscoPnniBackgroundInsignificantThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniBackgroundInsignificantThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniBackgroundInsignificantThreshold.setUnits("changes")
if mibBuilder.loadTexts:
    ciscoPnniBackgroundInsignificantThreshold.setDescription("Specifies the number of insignificant changes necessary to trigger a new computation of the background routes.")


class _CiscoPnniResourceMgmtPollInterval_Type(Integer32):
    """Custom type ciscoPnniResourceMgmtPollInterval based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CiscoPnniResourceMgmtPollInterval_Type.__name__ = "Integer32"
_CiscoPnniResourceMgmtPollInterval_Object = MibScalar
ciscoPnniResourceMgmtPollInterval = _CiscoPnniResourceMgmtPollInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 1, 4),
    _CiscoPnniResourceMgmtPollInterval_Type()
)
ciscoPnniResourceMgmtPollInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniResourceMgmtPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniResourceMgmtPollInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ciscoPnniResourceMgmtPollInterval.setDescription("Specifies how often PNNI polls resource management to update the values of local interface metrics and attributes. The value of this object impacts the number of new instances of PTSEs originated by this switching system. A larger interval reduces the number of new instances of PTSEs caused by interface traffic fluctuation. A smaller interval allows PNNI to track traffic fluctuations more quickly, at the expense of increased processing load. In normal situations, this object should not be changed from its default value. Care should be taken when adjusting this parameter so as not to overload switch processing.")


class _CiscoPnniAdminWeightMode_Type(Integer32):
    """Custom type ciscoPnniAdminWeightMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("uniform", 1),
          ("linespeed", 2))
    )


_CiscoPnniAdminWeightMode_Type.__name__ = "Integer32"
_CiscoPnniAdminWeightMode_Object = MibScalar
ciscoPnniAdminWeightMode = _CiscoPnniAdminWeightMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 1, 5),
    _CiscoPnniAdminWeightMode_Type()
)
ciscoPnniAdminWeightMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniAdminWeightMode.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniAdminWeightMode.setDescription("Specifies the mode of default administrative weight assignment for PNNI interfaces. When this value is set to `uniform', by default the administrative weight of each PNNI interface is set to 5040, as defined in the ATM Forum PNNI 1.0 Specification. When this value is set to `linespeed', by default the administrative weight is set based on the linespeed or maximum cell rate of the interface. In the absence of other constraints, the `uniform' mode causes PNNI routing to minimize the number of hops. Basing administrative weight on linespeed allows path selection to prefer paths along higher bandwidth interfaces.")


class _CiscoPnniMaxAdminWeightPercentage_Type(Integer32):
    """Custom type ciscoPnniMaxAdminWeightPercentage based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(100, 2000),
    )


_CiscoPnniMaxAdminWeightPercentage_Type.__name__ = "Integer32"
_CiscoPnniMaxAdminWeightPercentage_Object = MibScalar
ciscoPnniMaxAdminWeightPercentage = _CiscoPnniMaxAdminWeightPercentage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 1, 6),
    _CiscoPnniMaxAdminWeightPercentage_Type()
)
ciscoPnniMaxAdminWeightPercentage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniMaxAdminWeightPercentage.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniMaxAdminWeightPercentage.setDescription("Specifies the maximum acceptable administrative weight for alternate routes as a percentage factor of the least administrative weight of any route to the destination. The constraint on administrative weight only takes effect when background route computation is enabled. The constraint on administrative weight increases network efficiency under heavy loads by preventing alternate routes that use too many network resources from being specified. This constraint provides a generalized form of a hop count limit. The distinguished value zero indicates that there is no constraint on administrative weight for alternate routes. All other valid values are greater than or equal to 100 percent.")


class _CiscoPnniRouteOptimizationThreshold_Type(Integer32):
    """Custom type ciscoPnniRouteOptimizationThreshold based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 100),
    )


_CiscoPnniRouteOptimizationThreshold_Type.__name__ = "Integer32"
_CiscoPnniRouteOptimizationThreshold_Object = MibScalar
ciscoPnniRouteOptimizationThreshold = _CiscoPnniRouteOptimizationThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 1, 7),
    _CiscoPnniRouteOptimizationThreshold_Type()
)
ciscoPnniRouteOptimizationThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniRouteOptimizationThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniRouteOptimizationThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    ciscoPnniRouteOptimizationThreshold.setDescription("Specifies the percentage reduction in the administrative weight of the existing path required to trigger route optimization. When route optimization is enabled and the threshold is exceeded, the existing path is partially torn down and a new path is established.")
_CiscoPnniNode_ObjectIdentity = ObjectIdentity
ciscoPnniNode = _CiscoPnniNode_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 2)
)
_CiscoPnniNodeTable_Object = MibTable
ciscoPnniNodeTable = _CiscoPnniNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciscoPnniNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniNodeTable.setDescription("A table of cisco specific attributes that affect the operation of a PNNI logical node.")
_CiscoPnniNodeEntry_Object = MibTableRow
ciscoPnniNodeEntry = _CiscoPnniNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoPnniNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniNodeEntry.setDescription("An entry in the table, containing cisco specific information about a node in this switching system.")


class _CiscoPnniNodeAutoSummary_Type(TruthValue):
    """Custom type ciscoPnniNodeAutoSummary based on TruthValue"""
    defaultValue = 1


_CiscoPnniNodeAutoSummary_Type.__name__ = "TruthValue"
_CiscoPnniNodeAutoSummary_Object = MibTableColumn
ciscoPnniNodeAutoSummary = _CiscoPnniNodeAutoSummary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 2, 1, 1, 1),
    _CiscoPnniNodeAutoSummary_Type()
)
ciscoPnniNodeAutoSummary.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPnniNodeAutoSummary.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniNodeAutoSummary.setDescription("Specifies whether automatic generation of internal summary address(es) based on the switch address(es) or node ID is enabled. Automatically generated summary addresses can only be removed by setting this object to `false'. They cannot be removed through the pnniSummaryTable in the ATM Forum PNNI MIB. For lowest-level nodes with auto-summary enabled, each switching system generates one or more 13-byte summary address prefixes based on the switch address(es). Switch addresses are configured in the ciscoAtmSwAddrTable.")


class _CiscoPnniNodeRedistributeStatic_Type(TruthValue):
    """Custom type ciscoPnniNodeRedistributeStatic based on TruthValue"""
    defaultValue = 1


_CiscoPnniNodeRedistributeStatic_Type.__name__ = "TruthValue"
_CiscoPnniNodeRedistributeStatic_Object = MibTableColumn
ciscoPnniNodeRedistributeStatic = _CiscoPnniNodeRedistributeStatic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 2, 1, 1, 2),
    _CiscoPnniNodeRedistributeStatic_Type()
)
ciscoPnniNodeRedistributeStatic.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPnniNodeRedistributeStatic.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniNodeRedistributeStatic.setDescription("Specifies whether redistribution of ATM static routes to the PNNI routing domain is enabled. Exterior static routes are advertised in exterior reachable address PTSEs. Internal static routes are advertised in internal reachable address PTSEs.")


class _CiscoPnniNodePtseRequest_Type(Integer32):
    """Custom type ciscoPnniNodePtseRequest based on Integer32"""
    defaultValue = 32

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CiscoPnniNodePtseRequest_Type.__name__ = "Integer32"
_CiscoPnniNodePtseRequest_Object = MibTableColumn
ciscoPnniNodePtseRequest = _CiscoPnniNodePtseRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 2, 1, 1, 3),
    _CiscoPnniNodePtseRequest_Type()
)
ciscoPnniNodePtseRequest.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPnniNodePtseRequest.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniNodePtseRequest.setDescription("Specifies the maximum number of PTSEs that can be requested in one PTSE request packet.")
_CiscoPnniNodeName_Type = DisplayString
_CiscoPnniNodeName_Object = MibTableColumn
ciscoPnniNodeName = _CiscoPnniNodeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 2, 1, 1, 4),
    _CiscoPnniNodeName_Type()
)
ciscoPnniNodeName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPnniNodeName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniNodeName.setDescription("Specifies the textual name of the PNNI node. The node name is distributed to all other nodes via PNNI flooding, using a cisco specific encoding in the System Capabilities information group. This allows all cisco PNNI nodes to use this node name to identify this PNNI node. The default value of the node name is the value of the switching system's host name.")


class _CiscoPnniNodeScopeMappingMode_Type(Integer32):
    """Custom type ciscoPnniNodeScopeMappingMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("automatic", 1),
          ("manual", 2))
    )


_CiscoPnniNodeScopeMappingMode_Type.__name__ = "Integer32"
_CiscoPnniNodeScopeMappingMode_Object = MibTableColumn
ciscoPnniNodeScopeMappingMode = _CiscoPnniNodeScopeMappingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 2, 1, 1, 5),
    _CiscoPnniNodeScopeMappingMode_Type()
)
ciscoPnniNodeScopeMappingMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPnniNodeScopeMappingMode.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniNodeScopeMappingMode.setDescription("Specifies the configuration mode of the mapping from organizational scope values (used at UNI interfaces) to PNNI scope (i.e., in terms of PNNI routing level indicators). In `automatic' mode, for each organizational scope value the corresponding PNNI level is the minimum of the ATM Forum PNNI 1.0 default value (see Section 5.3.6 of PNNI 1.0) and the level l of this node: org scope ATM Forum default level auto mode level 1-3 96 min(l,96) 4-5 80 min(l,80) 6-7 72 min(l,72) 8-10 64 min(l,64) 11-12 48 min(l,48) 13-14 32 min(l,32) 15(global) 0 0 Use of the `automatic' mode ensures that all organizational scope values cover an area at least as wide as this node's peer group. When this object is written with the value `automatic', objects in the pnniScopeMappingEntry for this node are overwritten. These objects cannot be modified while this object is set to `automatic'. When this object is written with the value `manual', the objects in the pnniScopeMappingEntry for this node are allowed to be modified.")
_CiscoPnniInterface_ObjectIdentity = ObjectIdentity
ciscoPnniInterface = _CiscoPnniInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 3)
)
_CiscoPnniIfTable_Object = MibTable
ciscoPnniIfTable = _CiscoPnniIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoPnniIfTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniIfTable.setDescription("A table of cisco specific attributes used to configure a physical interface or subinterface on a switching system which is capable of being used for PNNI routing. Interfaces may represent physical connection points (i.e. copper/fiber connection points) or VPCs which have been configured for PNNI's use.")
_CiscoPnniIfEntry_Object = MibTableRow
ciscoPnniIfEntry = _CiscoPnniIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoPnniIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniIfEntry.setDescription("An entry in the table, containing cisco specific PNNI information about an interface in this switching system.")


class _CiscoPnniIfLinkSelection_Type(Integer32):
    """Custom type ciscoPnniIfLinkSelection based on Integer32"""
    defaultValue = 2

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
        *(("adminWeightMinimize", 1),
          ("blockingMinimize", 2),
          ("transmitSpeedMaximize", 3),
          ("loadBalance", 4))
    )


_CiscoPnniIfLinkSelection_Type.__name__ = "Integer32"
_CiscoPnniIfLinkSelection_Object = MibTableColumn
ciscoPnniIfLinkSelection = _CiscoPnniIfLinkSelection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 3, 1, 1, 1),
    _CiscoPnniIfLinkSelection_Type()
)
ciscoPnniIfLinkSelection.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniIfLinkSelection.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniIfLinkSelection.setDescription("For CBR or VBR call setups, specifies a method for selecting one link out of multiple links with sufficient resources to the same neighbor node. Link selection applies whenever the port specified in the Designated Transit List (DTL) is zero and there are multiple interfaces to the next node. Valid values are: adminWeightMinimize - transmits call on the interface with the lowest administrative weight, blockingMinimize - Minimizes subsequent call blocking, transmitSpeedMaximize - Transmits call on highest speed parallel link, loadBalance - Balances calls across all parallel links. When multiple parallel links are configured inconsistently, the order of precedence of configured values is `adminWeightMinimize', `blockingMinimize', `transmitSpeedMaximize', and then `loadBalance'; i.e., if any of the links is configured as adminWeightMinimize, that is used for the entire link group. For Best Effort call setups (UBR or ABR), load balancing is always used.")


class _CiscoPnniIfRouteOptimization_Type(Integer32):
    """Custom type ciscoPnniIfRouteOptimization based on Integer32"""
    defaultValue = 1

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
        *(("disable", 1),
          ("soft", 2),
          ("switched", 3),
          ("switchedAndSoft", 4))
    )


_CiscoPnniIfRouteOptimization_Type.__name__ = "Integer32"
_CiscoPnniIfRouteOptimization_Object = MibTableColumn
ciscoPnniIfRouteOptimization = _CiscoPnniIfRouteOptimization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 3, 1, 1, 2),
    _CiscoPnniIfRouteOptimization_Type()
)
ciscoPnniIfRouteOptimization.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimization.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimization.setDescription("To enable or disable the route optimization (automatic rerouting) feature on an ATM interface. To disable route optimization on the interface, set this object to 'disable'. To enable route optimization only for ATM soft PVCs on the interface, set this object to 'soft'. To enable route optimization only for ATM switched PVCs on the interface, set this object to 'switched'. To enable route optimization for both ATM soft PVCs and SVCs on the interface, set this object to 'switchedAndSoft'.")


class _CiscoPnniIfRouteOptimInterval_Type(Integer32):
    """Custom type ciscoPnniIfRouteOptimInterval based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 10000),
    )


_CiscoPnniIfRouteOptimInterval_Type.__name__ = "Integer32"
_CiscoPnniIfRouteOptimInterval_Object = MibTableColumn
ciscoPnniIfRouteOptimInterval = _CiscoPnniIfRouteOptimInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 3, 1, 1, 3),
    _CiscoPnniIfRouteOptimInterval_Type()
)
ciscoPnniIfRouteOptimInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimInterval.setDescription("Specifies how often route optimization takes place on this interface. This object applies only when the object ciscoPnniIfRouteOptimization is NOT set to 'disable'.")


class _CiscoPnniIfRouteOptimStartHour_Type(Integer32):
    """Custom type ciscoPnniIfRouteOptimStartHour based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CiscoPnniIfRouteOptimStartHour_Type.__name__ = "Integer32"
_CiscoPnniIfRouteOptimStartHour_Object = MibTableColumn
ciscoPnniIfRouteOptimStartHour = _CiscoPnniIfRouteOptimStartHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 3, 1, 1, 4),
    _CiscoPnniIfRouteOptimStartHour_Type()
)
ciscoPnniIfRouteOptimStartHour.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimStartHour.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimStartHour.setUnits("hour")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimStartHour.setDescription("Specifies the start hour of Time-of-Day route optimization on an ATM interface. This object applies only when the object ciscoPnniIfRouteOptimization is NOT set to 'disable'.")


class _CiscoPnniIfRouteOptimStartMinute_Type(Integer32):
    """Custom type ciscoPnniIfRouteOptimStartMinute based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CiscoPnniIfRouteOptimStartMinute_Type.__name__ = "Integer32"
_CiscoPnniIfRouteOptimStartMinute_Object = MibTableColumn
ciscoPnniIfRouteOptimStartMinute = _CiscoPnniIfRouteOptimStartMinute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 3, 1, 1, 5),
    _CiscoPnniIfRouteOptimStartMinute_Type()
)
ciscoPnniIfRouteOptimStartMinute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimStartMinute.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimStartMinute.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimStartMinute.setDescription("Specifies the start minute of Time-of-Day route optimization on an ATM interface. This object applies only when the object ciscoPnniIfRouteOptimization is NOT set to 'disable'.")


class _CiscoPnniIfRouteOptimEndHour_Type(Integer32):
    """Custom type ciscoPnniIfRouteOptimEndHour based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CiscoPnniIfRouteOptimEndHour_Type.__name__ = "Integer32"
_CiscoPnniIfRouteOptimEndHour_Object = MibTableColumn
ciscoPnniIfRouteOptimEndHour = _CiscoPnniIfRouteOptimEndHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 3, 1, 1, 6),
    _CiscoPnniIfRouteOptimEndHour_Type()
)
ciscoPnniIfRouteOptimEndHour.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimEndHour.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimEndHour.setUnits("hour")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimEndHour.setDescription("Specifies the end hour of Time-Of-Day route optimization on an ATM interface. This object applies only when the object ciscoPnniIfRouteOptimization is NOT set to 'disable'.")


class _CiscoPnniIfRouteOptimEndMinute_Type(Integer32):
    """Custom type ciscoPnniIfRouteOptimEndMinute based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CiscoPnniIfRouteOptimEndMinute_Type.__name__ = "Integer32"
_CiscoPnniIfRouteOptimEndMinute_Object = MibTableColumn
ciscoPnniIfRouteOptimEndMinute = _CiscoPnniIfRouteOptimEndMinute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 3, 1, 1, 7),
    _CiscoPnniIfRouteOptimEndMinute_Type()
)
ciscoPnniIfRouteOptimEndMinute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimEndMinute.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimEndMinute.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoPnniIfRouteOptimEndMinute.setDescription("Specifies the end minute of Time-Of-Day route optimization on an ATM interface. This object applies only when the object ciscoPnniIfRouteOptimization is NOT set to 'disable'.")
_CiscoPnniPrecedence_ObjectIdentity = ObjectIdentity
ciscoPnniPrecedence = _CiscoPnniPrecedence_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 4)
)
_CiscoPnniPrecedenceTable_Object = MibTable
ciscoPnniPrecedenceTable = _CiscoPnniPrecedenceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ciscoPnniPrecedenceTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniPrecedenceTable.setDescription("A table that specifies the precedence of different types of reachable addresses.")
_CiscoPnniPrecedenceEntry_Object = MibTableRow
ciscoPnniPrecedenceEntry = _CiscoPnniPrecedenceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 4, 1, 1)
)
ciscoPnniPrecedenceEntry.setIndexNames(
    (0, "CISCO-PNNI-MIB", "ciscoPnniPrecedenceAddressType"),
)
if mibBuilder.loadTexts:
    ciscoPnniPrecedenceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniPrecedenceEntry.setDescription("An entry in the table, containing information about the precedence of a specific reachable address type. One row is created by the managed system for each reachable address type.")


class _CiscoPnniPrecedenceAddressType_Type(Integer32):
    """Custom type ciscoPnniPrecedenceAddressType based on Integer32"""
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
        *(("staticLocalInternalWithMetrics", 1),
          ("staticLocalExterior", 2),
          ("staticLocalExteriorWithMetrics", 3),
          ("pnniRemoteInternal", 4),
          ("pnniRemoteInternalWithMetrics", 5),
          ("pnniRemoteExterior", 6),
          ("pnniRemoteExteriorWithMetrics", 7))
    )


_CiscoPnniPrecedenceAddressType_Type.__name__ = "Integer32"
_CiscoPnniPrecedenceAddressType_Object = MibTableColumn
ciscoPnniPrecedenceAddressType = _CiscoPnniPrecedenceAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 4, 1, 1, 1),
    _CiscoPnniPrecedenceAddressType_Type()
)
ciscoPnniPrecedenceAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoPnniPrecedenceAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniPrecedenceAddressType.setDescription("The reachable address type for which the precedence is specified.")


class _CiscoPnniPrecedenceValue_Type(Integer32):
    """Custom type ciscoPnniPrecedenceValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 4),
    )


_CiscoPnniPrecedenceValue_Type.__name__ = "Integer32"
_CiscoPnniPrecedenceValue_Object = MibTableColumn
ciscoPnniPrecedenceValue = _CiscoPnniPrecedenceValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 4, 1, 1, 2),
    _CiscoPnniPrecedenceValue_Type()
)
ciscoPnniPrecedenceValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoPnniPrecedenceValue.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniPrecedenceValue.setDescription("Specifies the precedence of a reachable address type. When there are multiple reachable address types associated with the longest match reachable address prefix, the route selection algorithm first attempts to find routes to reachable address types of greatest precedence. Among routes to the same longest match reachable address prefix with the same reachable address type, routes with the least total administrative weight are preferred. Smaller values take precedence over larger values. Local internal reachable addresses, whether learned through ILMI or as static routes, are given the highest priority (i.e. 1).")
_CiscoPnniRouteAddr_ObjectIdentity = ObjectIdentity
ciscoPnniRouteAddr = _CiscoPnniRouteAddr_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 5)
)
_CiscoPnniRouteAddrTable_Object = MibTable
ciscoPnniRouteAddrTable = _CiscoPnniRouteAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ciscoPnniRouteAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniRouteAddrTable.setDescription("A table of cisco specific attributes used to configure cisco specific properties of ATM static routes.")
_CiscoPnniRouteAddrEntry_Object = MibTableRow
ciscoPnniRouteAddrEntry = _CiscoPnniRouteAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 5, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoPnniRouteAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniRouteAddrEntry.setDescription("An entry in the table, containing cisco specific PNNI information about a reachable address prefix.")


class _CiscoPnniRouteAddrForwardingE164Address_Type(E164Address):
    """Custom type ciscoPnniRouteAddrForwardingE164Address based on E164Address"""
    defaultHexValue = ""


_CiscoPnniRouteAddrForwardingE164Address_Type.__name__ = "E164Address"
_CiscoPnniRouteAddrForwardingE164Address_Object = MibTableColumn
ciscoPnniRouteAddrForwardingE164Address = _CiscoPnniRouteAddrForwardingE164Address_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 1, 5, 1, 1, 1),
    _CiscoPnniRouteAddrForwardingE164Address_Type()
)
ciscoPnniRouteAddrForwardingE164Address.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPnniRouteAddrForwardingE164Address.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniRouteAddrForwardingE164Address.setDescription("The native E.164 address used as the called party address when the call matching pnniRouteAddrAddress is forwarded across the interface identified by pnniRouteAddrIfIndex. If this address is specified, the received called party address is passed on as the called party subaddress, and the received calling party address (if any) is passed on as the calling party subaddress. The specified address is ignored if the value of pnniRouteAddrProto is `pnni', the value of pnniRouteAddrType is `reject', or the node identified by pnniRouteAddrAdvertisingNodeId is not instantiated in this switching system. If no address is specified, the received called party address and calling party address are passed on unchanged.")
_CiscoPnniMIBConformance_ObjectIdentity = ObjectIdentity
ciscoPnniMIBConformance = _CiscoPnniMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 3)
)
_CiscoPnniMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPnniMIBCompliances = _CiscoPnniMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 3, 1)
)
_CiscoPnniMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPnniMIBGroups = _CiscoPnniMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 3, 2)
)
pnniNodeEntry.registerAugmentions(
    ("CISCO-PNNI-MIB",
     "ciscoPnniNodeEntry")
)
ciscoPnniNodeEntry.setIndexNames(*pnniNodeEntry.getIndexNames())
pnniIfEntry.registerAugmentions(
    ("CISCO-PNNI-MIB",
     "ciscoPnniIfEntry")
)
ciscoPnniIfEntry.setIndexNames(*pnniIfEntry.getIndexNames())
pnniRouteAddrEntry.registerAugmentions(
    ("CISCO-PNNI-MIB",
     "ciscoPnniRouteAddrEntry")
)
ciscoPnniRouteAddrEntry.setIndexNames(*pnniRouteAddrEntry.getIndexNames())

# Managed Objects groups

ciscoPnniBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 3, 2, 1)
)
ciscoPnniBasicGroup.setObjects(
      *(("CISCO-PNNI-MIB", "ciscoPnniBackgroundRoutes"),
        ("CISCO-PNNI-MIB", "ciscoPnniBackgroundPollInterval"),
        ("CISCO-PNNI-MIB", "ciscoPnniBackgroundInsignificantThreshold"),
        ("CISCO-PNNI-MIB", "ciscoPnniResourceMgmtPollInterval"),
        ("CISCO-PNNI-MIB", "ciscoPnniAdminWeightMode"),
        ("CISCO-PNNI-MIB", "ciscoPnniMaxAdminWeightPercentage"),
        ("CISCO-PNNI-MIB", "ciscoPnniNodeAutoSummary"),
        ("CISCO-PNNI-MIB", "ciscoPnniNodeRedistributeStatic"),
        ("CISCO-PNNI-MIB", "ciscoPnniNodePtseRequest"),
        ("CISCO-PNNI-MIB", "ciscoPnniNodeName"),
        ("CISCO-PNNI-MIB", "ciscoPnniNodeScopeMappingMode"),
        ("CISCO-PNNI-MIB", "ciscoPnniIfLinkSelection"),
        ("CISCO-PNNI-MIB", "ciscoPnniPrecedenceValue"),
        ("CISCO-PNNI-MIB", "ciscoPnniRouteAddrForwardingE164Address"))
)
if mibBuilder.loadTexts:
    ciscoPnniBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniBasicGroup.setDescription("A collection of cisco specific MIB objects used for management of PNNI routing.")

ciscoPnniRouteOptimizationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 3, 2, 2)
)
ciscoPnniRouteOptimizationGroup.setObjects(
      *(("CISCO-PNNI-MIB", "ciscoPnniRouteOptimizationThreshold"),
        ("CISCO-PNNI-MIB", "ciscoPnniIfRouteOptimization"),
        ("CISCO-PNNI-MIB", "ciscoPnniIfRouteOptimInterval"),
        ("CISCO-PNNI-MIB", "ciscoPnniIfRouteOptimStartHour"),
        ("CISCO-PNNI-MIB", "ciscoPnniIfRouteOptimStartMinute"),
        ("CISCO-PNNI-MIB", "ciscoPnniIfRouteOptimEndHour"),
        ("CISCO-PNNI-MIB", "ciscoPnniIfRouteOptimEndMinute"))
)
if mibBuilder.loadTexts:
    ciscoPnniRouteOptimizationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPnniRouteOptimizationGroup.setDescription("A collection of cisco specific MIB objects used for management of route optimization.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoPnniMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 65, 3, 1, 1)
)
ciscoPnniMIBCompliance.setObjects(
      *(("CISCO-PNNI-MIB", "ciscoPnniBasicGroup"),
        ("CISCO-PNNI-MIB", "ciscoPnniRouteOptimizationGroup"))
)
if mibBuilder.loadTexts:
    ciscoPnniMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPnniMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco PNNI MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PNNI-MIB",
    **{"E164Address": E164Address,
       "ciscoPnniMIB": ciscoPnniMIB,
       "ciscoPnniMIBObjects": ciscoPnniMIBObjects,
       "ciscoPnniBase": ciscoPnniBase,
       "ciscoPnniBackgroundRoutes": ciscoPnniBackgroundRoutes,
       "ciscoPnniBackgroundPollInterval": ciscoPnniBackgroundPollInterval,
       "ciscoPnniBackgroundInsignificantThreshold": ciscoPnniBackgroundInsignificantThreshold,
       "ciscoPnniResourceMgmtPollInterval": ciscoPnniResourceMgmtPollInterval,
       "ciscoPnniAdminWeightMode": ciscoPnniAdminWeightMode,
       "ciscoPnniMaxAdminWeightPercentage": ciscoPnniMaxAdminWeightPercentage,
       "ciscoPnniRouteOptimizationThreshold": ciscoPnniRouteOptimizationThreshold,
       "ciscoPnniNode": ciscoPnniNode,
       "ciscoPnniNodeTable": ciscoPnniNodeTable,
       "ciscoPnniNodeEntry": ciscoPnniNodeEntry,
       "ciscoPnniNodeAutoSummary": ciscoPnniNodeAutoSummary,
       "ciscoPnniNodeRedistributeStatic": ciscoPnniNodeRedistributeStatic,
       "ciscoPnniNodePtseRequest": ciscoPnniNodePtseRequest,
       "ciscoPnniNodeName": ciscoPnniNodeName,
       "ciscoPnniNodeScopeMappingMode": ciscoPnniNodeScopeMappingMode,
       "ciscoPnniInterface": ciscoPnniInterface,
       "ciscoPnniIfTable": ciscoPnniIfTable,
       "ciscoPnniIfEntry": ciscoPnniIfEntry,
       "ciscoPnniIfLinkSelection": ciscoPnniIfLinkSelection,
       "ciscoPnniIfRouteOptimization": ciscoPnniIfRouteOptimization,
       "ciscoPnniIfRouteOptimInterval": ciscoPnniIfRouteOptimInterval,
       "ciscoPnniIfRouteOptimStartHour": ciscoPnniIfRouteOptimStartHour,
       "ciscoPnniIfRouteOptimStartMinute": ciscoPnniIfRouteOptimStartMinute,
       "ciscoPnniIfRouteOptimEndHour": ciscoPnniIfRouteOptimEndHour,
       "ciscoPnniIfRouteOptimEndMinute": ciscoPnniIfRouteOptimEndMinute,
       "ciscoPnniPrecedence": ciscoPnniPrecedence,
       "ciscoPnniPrecedenceTable": ciscoPnniPrecedenceTable,
       "ciscoPnniPrecedenceEntry": ciscoPnniPrecedenceEntry,
       "ciscoPnniPrecedenceAddressType": ciscoPnniPrecedenceAddressType,
       "ciscoPnniPrecedenceValue": ciscoPnniPrecedenceValue,
       "ciscoPnniRouteAddr": ciscoPnniRouteAddr,
       "ciscoPnniRouteAddrTable": ciscoPnniRouteAddrTable,
       "ciscoPnniRouteAddrEntry": ciscoPnniRouteAddrEntry,
       "ciscoPnniRouteAddrForwardingE164Address": ciscoPnniRouteAddrForwardingE164Address,
       "ciscoPnniMIBConformance": ciscoPnniMIBConformance,
       "ciscoPnniMIBCompliances": ciscoPnniMIBCompliances,
       "ciscoPnniMIBCompliance": ciscoPnniMIBCompliance,
       "ciscoPnniMIBGroups": ciscoPnniMIBGroups,
       "ciscoPnniBasicGroup": ciscoPnniBasicGroup,
       "ciscoPnniRouteOptimizationGroup": ciscoPnniRouteOptimizationGroup}
)
