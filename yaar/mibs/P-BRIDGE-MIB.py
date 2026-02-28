# SNMP MIB module (P-BRIDGE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\P-BRIDGE.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:41 2026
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

(dot1dBasePort,
 dot1dBasePortEntry,
 dot1dBridge,
 dot1dTp,
 dot1dTpPort) = mibBuilder.importSymbols(
    "BRIDGE-MIB",
    "dot1dBasePort",
    "dot1dBasePortEntry",
    "dot1dBridge",
    "dot1dTp",
    "dot1dTpPort")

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
 MacAddress,
 PhysAddress,
 TextualConvention,
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

pBridgeMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 17, 6)
)
if mibBuilder.loadTexts:
    pBridgeMIB.setRevisions(
        ("1999-08-25 00:00",)
    )
if mibBuilder.loadTexts:
    pBridgeMIB.setLastUpdated("9908250000Z")
if mibBuilder.loadTexts:
    pBridgeMIB.setOrganization("IETF Bridge MIB Working Group")
if mibBuilder.loadTexts:
    pBridgeMIB.setContactInfo(" Les Bell Postal: 3Com Europe Ltd. 3Com Centre, Boundary Way Hemel Hempstead, Herts. HP2 7YU UK Phone: +44 1442 438025 Email: Les_Bell@3Com.com Andrew Smith Postal: Extreme Networks 3585 Monroe St. Santa Clara CA 95051 USA Phone: +1 408 579 2821 Email: andrew@extremenetworks.com Paul Langille Postal: Newbridge Networks 5 Corporate Drive Andover, MA 01810 USA Phone: +1 978 691 4665 Email: langille@newbridge.com Anil Rijhsinghani Postal: Cabletron Systems 50 Minuteman Road Andover, MA 01810 USA Phone: +1 978 684 1295 Email: anil@cabletron.com Keith McCloghrie Postal: cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Phone: +1 408 526 5260 Email: kzm@cisco.com")
if mibBuilder.loadTexts:
    pBridgeMIB.setDescription("The Bridge MIB Extension module for managing Priority and Multicast Filtering, defined by IEEE 802.1D-1998.")


# Types definitions


# TEXTUAL-CONVENTIONS



class EnabledStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )

    if mibBuilder.loadTexts:
        description = "A simple status value for the object."


# MIB Managed Objects in the order of their OIDs

_Dot1dTpHCPortTable_Object = MibTable
dot1dTpHCPortTable = _Dot1dTpHCPortTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 5)
)
if mibBuilder.loadTexts:
    dot1dTpHCPortTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpHCPortTable.setDescription("A table that contains information about every high capacity port that is associated with this transparent bridge.")
_Dot1dTpHCPortEntry_Object = MibTableRow
dot1dTpHCPortEntry = _Dot1dTpHCPortEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 5, 1)
)
dot1dTpHCPortEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dTpPort"),
)
if mibBuilder.loadTexts:
    dot1dTpHCPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpHCPortEntry.setDescription("Statistics information for each high capacity port of a transparent bridge.")
_Dot1dTpHCPortInFrames_Type = Counter64
_Dot1dTpHCPortInFrames_Object = MibTableColumn
dot1dTpHCPortInFrames = _Dot1dTpHCPortInFrames_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 5, 1, 1),
    _Dot1dTpHCPortInFrames_Type()
)
dot1dTpHCPortInFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpHCPortInFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpHCPortInFrames.setReference("ISO/IEC 15802-3 Section 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpHCPortInFrames.setDescription("The number of frames that have been received by this port from its segment. Note that a frame received on the interface corresponding to this port is only counted by this object if and only if it is for a protocol being processed by the local bridging function, including bridge management frames.")
_Dot1dTpHCPortOutFrames_Type = Counter64
_Dot1dTpHCPortOutFrames_Object = MibTableColumn
dot1dTpHCPortOutFrames = _Dot1dTpHCPortOutFrames_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 5, 1, 2),
    _Dot1dTpHCPortOutFrames_Type()
)
dot1dTpHCPortOutFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpHCPortOutFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpHCPortOutFrames.setReference("ISO/IEC 15802-3 Section 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpHCPortOutFrames.setDescription("The number of frames that have been transmitted by this port to its segment. Note that a frame transmitted on the interface corresponding to this port is only counted by this object if and only if it is for a protocol being processed by the local bridging function, including bridge management frames.")
_Dot1dTpHCPortInDiscards_Type = Counter64
_Dot1dTpHCPortInDiscards_Object = MibTableColumn
dot1dTpHCPortInDiscards = _Dot1dTpHCPortInDiscards_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 5, 1, 3),
    _Dot1dTpHCPortInDiscards_Type()
)
dot1dTpHCPortInDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpHCPortInDiscards.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpHCPortInDiscards.setReference("ISO/IEC 15802-3 Section 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpHCPortInDiscards.setDescription("Count of valid frames that have been received by this port from its segment which were discarded (i.e., filtered) by the Forwarding Process.")
_Dot1dTpPortOverflowTable_Object = MibTable
dot1dTpPortOverflowTable = _Dot1dTpPortOverflowTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 6)
)
if mibBuilder.loadTexts:
    dot1dTpPortOverflowTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortOverflowTable.setDescription("A table that contains the most-significant bits of statistics counters for ports that are associated with this transparent bridge that are on high capacity interfaces, as defined in the conformance clauses for this table. This table is provided as a way to read 64-bit counters for agents which support only SNMPv1. Note that the reporting of most-significant and least-significant counter bits separately runs the risk of missing an overflow of the lower bits in the interval between sampling. The manager must be aware of this possibility, even within the same varbindlist, when interpreting the results of a request or asynchronous notification.")
_Dot1dTpPortOverflowEntry_Object = MibTableRow
dot1dTpPortOverflowEntry = _Dot1dTpPortOverflowEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 6, 1)
)
dot1dTpPortOverflowEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dTpPort"),
)
if mibBuilder.loadTexts:
    dot1dTpPortOverflowEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortOverflowEntry.setDescription("The most significant bits of statistics counters for a high capacity interface of a transparent bridge. Each object is associated with a corresponding object in dot1dTpPortTable which indicates the least significant bits of the counter.")
_Dot1dTpPortInOverflowFrames_Type = Counter32
_Dot1dTpPortInOverflowFrames_Object = MibTableColumn
dot1dTpPortInOverflowFrames = _Dot1dTpPortInOverflowFrames_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 6, 1, 1),
    _Dot1dTpPortInOverflowFrames_Type()
)
dot1dTpPortInOverflowFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpPortInOverflowFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortInOverflowFrames.setReference("ISO/IEC 15802-3 Section 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpPortInOverflowFrames.setDescription("The number of times the associated dot1dTpPortInFrames counter has overflowed.")
_Dot1dTpPortOutOverflowFrames_Type = Counter32
_Dot1dTpPortOutOverflowFrames_Object = MibTableColumn
dot1dTpPortOutOverflowFrames = _Dot1dTpPortOutOverflowFrames_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 6, 1, 2),
    _Dot1dTpPortOutOverflowFrames_Type()
)
dot1dTpPortOutOverflowFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpPortOutOverflowFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortOutOverflowFrames.setReference("ISO/IEC 15802-3 Section 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpPortOutOverflowFrames.setDescription("The number of times the associated dot1dTpPortOutFrames counter has overflowed.")
_Dot1dTpPortInOverflowDiscards_Type = Counter32
_Dot1dTpPortInOverflowDiscards_Object = MibTableColumn
dot1dTpPortInOverflowDiscards = _Dot1dTpPortInOverflowDiscards_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 6, 1, 3),
    _Dot1dTpPortInOverflowDiscards_Type()
)
dot1dTpPortInOverflowDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpPortInOverflowDiscards.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortInOverflowDiscards.setReference("ISO/IEC 15802-3 Section 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpPortInOverflowDiscards.setDescription("The number of times the associated dot1dTpPortInDiscards counter has overflowed.")
_PBridgeMIBObjects_ObjectIdentity = ObjectIdentity
pBridgeMIBObjects = _PBridgeMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 6, 1)
)
_Dot1dExtBase_ObjectIdentity = ObjectIdentity
dot1dExtBase = _Dot1dExtBase_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 1)
)


class _Dot1dDeviceCapabilities_Type(Bits):
    """Custom type dot1dDeviceCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("dot1dExtendedFilteringServices", 0),
          ("dot1dTrafficClasses", 1),
          ("dot1qStaticEntryIndividualPort", 2),
          ("dot1qIVLCapable", 3),
          ("dot1qSVLCapable", 4),
          ("dot1qHybridCapable", 5),
          ("dot1qConfigurablePvidTagging", 6),
          ("dot1dLocalVlanCapable", 7))
    )

_Dot1dDeviceCapabilities_Type.__name__ = "Bits"
_Dot1dDeviceCapabilities_Object = MibScalar
dot1dDeviceCapabilities = _Dot1dDeviceCapabilities_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 1, 1),
    _Dot1dDeviceCapabilities_Type()
)
dot1dDeviceCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dDeviceCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    dot1dDeviceCapabilities.setReference("ISO/IEC 15802-3 Section 5.2, IEEE 802.1Q/D11 Section 5.2, 12.10.1.1.3/b/2")
if mibBuilder.loadTexts:
    dot1dDeviceCapabilities.setDescription("Indicates the optional parts of IEEE 802.1D and 802.1Q that are implemented by this device and are manageable through this MIB. Capabilities that are allowed on a per-port basis are indicated in dot1dPortCapabilities.")


class _Dot1dTrafficClassesEnabled_Type(TruthValue):
    """Custom type dot1dTrafficClassesEnabled based on TruthValue"""
    defaultValue = 1


_Dot1dTrafficClassesEnabled_Type.__name__ = "TruthValue"
_Dot1dTrafficClassesEnabled_Object = MibScalar
dot1dTrafficClassesEnabled = _Dot1dTrafficClassesEnabled_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 1, 2),
    _Dot1dTrafficClassesEnabled_Type()
)
dot1dTrafficClassesEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dTrafficClassesEnabled.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTrafficClassesEnabled.setDescription("The value true(1) indicates that Traffic Classes are enabled on this bridge. When false(2), the bridge operates with a single priority level for all traffic.")


class _Dot1dGmrpStatus_Type(EnabledStatus):
    """Custom type dot1dGmrpStatus based on EnabledStatus"""
    defaultValue = 1


_Dot1dGmrpStatus_Type.__name__ = "EnabledStatus"
_Dot1dGmrpStatus_Object = MibScalar
dot1dGmrpStatus = _Dot1dGmrpStatus_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 1, 3),
    _Dot1dGmrpStatus_Type()
)
dot1dGmrpStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dGmrpStatus.setStatus("current")
if mibBuilder.loadTexts:
    dot1dGmrpStatus.setDescription("The administrative status requested by management for GMRP. The value enabled(1) indicates that GMRP should be enabled on this device, in all VLANs, on all ports for which it has not been specifically disabled. When disabled(2), GMRP is disabled, in all VLANs, on all ports and all GMRP packets will be forwarded transparently. This object affects both Applicant and Registrar state machines. A transition from disabled(2) to enabled(1) will cause a reset of all GMRP state machines on all ports.")
_Dot1dPortCapabilitiesTable_Object = MibTable
dot1dPortCapabilitiesTable = _Dot1dPortCapabilitiesTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 1, 4)
)
if mibBuilder.loadTexts:
    dot1dPortCapabilitiesTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortCapabilitiesTable.setDescription("A table that contains capabilities information about every port that is associated with this bridge.")
_Dot1dPortCapabilitiesEntry_Object = MibTableRow
dot1dPortCapabilitiesEntry = _Dot1dPortCapabilitiesEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    dot1dPortCapabilitiesEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortCapabilitiesEntry.setDescription("A set of capabilities information about this port indexed by dot1dBasePort.")


class _Dot1dPortCapabilities_Type(Bits):
    """Custom type dot1dPortCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("dot1qDot1qTagging", 0),
          ("dot1qConfigurableAcceptableFrameTypes", 1),
          ("dot1qIngressFiltering", 2))
    )

_Dot1dPortCapabilities_Type.__name__ = "Bits"
_Dot1dPortCapabilities_Object = MibTableColumn
dot1dPortCapabilities = _Dot1dPortCapabilities_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 1, 4, 1, 1),
    _Dot1dPortCapabilities_Type()
)
dot1dPortCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dPortCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortCapabilities.setReference("ISO/IEC 15802-3 Section 5.2, IEEE 802.1Q/D11 Section 5.2")
if mibBuilder.loadTexts:
    dot1dPortCapabilities.setDescription("Indicates the parts of IEEE 802.1D and 802.1Q that are optional on a per-port basis that are implemented by this device and are manageable through this MIB.")
_Dot1dPriority_ObjectIdentity = ObjectIdentity
dot1dPriority = _Dot1dPriority_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2)
)
_Dot1dPortPriorityTable_Object = MibTable
dot1dPortPriorityTable = _Dot1dPortPriorityTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 1)
)
if mibBuilder.loadTexts:
    dot1dPortPriorityTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortPriorityTable.setDescription("A table that contains information about every port that is associated with this transparent bridge.")
_Dot1dPortPriorityEntry_Object = MibTableRow
dot1dPortPriorityEntry = _Dot1dPortPriorityEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    dot1dPortPriorityEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortPriorityEntry.setDescription("A list of Default User Priorities for each port of a transparent bridge. This is indexed by dot1dBasePort.")


class _Dot1dPortDefaultUserPriority_Type(Integer32):
    """Custom type dot1dPortDefaultUserPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_Dot1dPortDefaultUserPriority_Type.__name__ = "Integer32"
_Dot1dPortDefaultUserPriority_Object = MibTableColumn
dot1dPortDefaultUserPriority = _Dot1dPortDefaultUserPriority_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 1, 1, 1),
    _Dot1dPortDefaultUserPriority_Type()
)
dot1dPortDefaultUserPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dPortDefaultUserPriority.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortDefaultUserPriority.setDescription("The default ingress User Priority for this port. This only has effect on media, such as Ethernet, that do not support native User Priority.")


class _Dot1dPortNumTrafficClasses_Type(Integer32):
    """Custom type dot1dPortNumTrafficClasses based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_Dot1dPortNumTrafficClasses_Type.__name__ = "Integer32"
_Dot1dPortNumTrafficClasses_Object = MibTableColumn
dot1dPortNumTrafficClasses = _Dot1dPortNumTrafficClasses_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 1, 1, 2),
    _Dot1dPortNumTrafficClasses_Type()
)
dot1dPortNumTrafficClasses.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dPortNumTrafficClasses.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortNumTrafficClasses.setDescription("The number of egress traffic classes supported on this port. This object may optionally be read-only.")
_Dot1dUserPriorityRegenTable_Object = MibTable
dot1dUserPriorityRegenTable = _Dot1dUserPriorityRegenTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 2)
)
if mibBuilder.loadTexts:
    dot1dUserPriorityRegenTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dUserPriorityRegenTable.setReference("ISO/IEC 15802-3 Section 6.4")
if mibBuilder.loadTexts:
    dot1dUserPriorityRegenTable.setDescription("A list of Regenerated User Priorities for each received User Priority on each port of a bridge. The Regenerated User Priority value may be used to index the Traffic Class Table for each input port. This only has effect on media that support native User Priority. The default values for Regenerated User Priorities are the same as the User Priorities.")
_Dot1dUserPriorityRegenEntry_Object = MibTableRow
dot1dUserPriorityRegenEntry = _Dot1dUserPriorityRegenEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 2, 1)
)
dot1dUserPriorityRegenEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dBasePort"),
    (0, "P-BRIDGE-MIB", "dot1dUserPriority"),
)
if mibBuilder.loadTexts:
    dot1dUserPriorityRegenEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dUserPriorityRegenEntry.setDescription("A mapping of incoming User Priority to a Regenerated User Priority.")


class _Dot1dUserPriority_Type(Integer32):
    """Custom type dot1dUserPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_Dot1dUserPriority_Type.__name__ = "Integer32"
_Dot1dUserPriority_Object = MibTableColumn
dot1dUserPriority = _Dot1dUserPriority_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 2, 1, 1),
    _Dot1dUserPriority_Type()
)
dot1dUserPriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dot1dUserPriority.setStatus("current")
if mibBuilder.loadTexts:
    dot1dUserPriority.setDescription("The User Priority for a frame received on this port.")


class _Dot1dRegenUserPriority_Type(Integer32):
    """Custom type dot1dRegenUserPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_Dot1dRegenUserPriority_Type.__name__ = "Integer32"
_Dot1dRegenUserPriority_Object = MibTableColumn
dot1dRegenUserPriority = _Dot1dRegenUserPriority_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 2, 1, 2),
    _Dot1dRegenUserPriority_Type()
)
dot1dRegenUserPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dRegenUserPriority.setStatus("current")
if mibBuilder.loadTexts:
    dot1dRegenUserPriority.setDescription("The Regenerated User Priority the incoming User Priority is mapped to for this port.")
_Dot1dTrafficClassTable_Object = MibTable
dot1dTrafficClassTable = _Dot1dTrafficClassTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 3)
)
if mibBuilder.loadTexts:
    dot1dTrafficClassTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTrafficClassTable.setReference("ISO/IEC 15802-3 Table 7-2")
if mibBuilder.loadTexts:
    dot1dTrafficClassTable.setDescription("A table mapping evaluated User Priority to Traffic Class, for forwarding by the bridge. Traffic class is a number in the range (0..(dot1dPortNumTrafficClasses-1)).")
_Dot1dTrafficClassEntry_Object = MibTableRow
dot1dTrafficClassEntry = _Dot1dTrafficClassEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 3, 1)
)
dot1dTrafficClassEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dBasePort"),
    (0, "P-BRIDGE-MIB", "dot1dTrafficClassPriority"),
)
if mibBuilder.loadTexts:
    dot1dTrafficClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTrafficClassEntry.setDescription("User Priority to Traffic Class mapping.")


class _Dot1dTrafficClassPriority_Type(Integer32):
    """Custom type dot1dTrafficClassPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_Dot1dTrafficClassPriority_Type.__name__ = "Integer32"
_Dot1dTrafficClassPriority_Object = MibTableColumn
dot1dTrafficClassPriority = _Dot1dTrafficClassPriority_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 3, 1, 1),
    _Dot1dTrafficClassPriority_Type()
)
dot1dTrafficClassPriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dot1dTrafficClassPriority.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTrafficClassPriority.setDescription("The Priority value determined for the received frame. This value is equivalent to the priority indicated in the tagged frame received, or one of the evaluated priorities, determined according to the media-type. For untagged frames received from Ethernet media, this value is equal to the dot1dPortDefaultUserPriority value for the ingress port. For untagged frames received from non-Ethernet media, this value is equal to the dot1dRegenUserPriority value for the ingress port and media-specific user priority.")


class _Dot1dTrafficClass_Type(Integer32):
    """Custom type dot1dTrafficClass based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_Dot1dTrafficClass_Type.__name__ = "Integer32"
_Dot1dTrafficClass_Object = MibTableColumn
dot1dTrafficClass = _Dot1dTrafficClass_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 3, 1, 2),
    _Dot1dTrafficClass_Type()
)
dot1dTrafficClass.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dTrafficClass.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTrafficClass.setDescription("The Traffic Class the received frame is mapped to.")
_Dot1dPortOutboundAccessPriorityTable_Object = MibTable
dot1dPortOutboundAccessPriorityTable = _Dot1dPortOutboundAccessPriorityTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 4)
)
if mibBuilder.loadTexts:
    dot1dPortOutboundAccessPriorityTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortOutboundAccessPriorityTable.setReference("ISO/IEC 15802-3 Table 7-3")
if mibBuilder.loadTexts:
    dot1dPortOutboundAccessPriorityTable.setDescription("A table mapping Regenerated User Priority to Outbound Access Priority. This is a fixed mapping for all port types, with two options for 802.5 Token Ring.")
_Dot1dPortOutboundAccessPriorityEntry_Object = MibTableRow
dot1dPortOutboundAccessPriorityEntry = _Dot1dPortOutboundAccessPriorityEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 4, 1)
)
dot1dPortOutboundAccessPriorityEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dBasePort"),
    (0, "P-BRIDGE-MIB", "dot1dRegenUserPriority"),
)
if mibBuilder.loadTexts:
    dot1dPortOutboundAccessPriorityEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortOutboundAccessPriorityEntry.setDescription("Regenerated User Priority to Outbound Access Priority mapping.")


class _Dot1dPortOutboundAccessPriority_Type(Integer32):
    """Custom type dot1dPortOutboundAccessPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_Dot1dPortOutboundAccessPriority_Type.__name__ = "Integer32"
_Dot1dPortOutboundAccessPriority_Object = MibTableColumn
dot1dPortOutboundAccessPriority = _Dot1dPortOutboundAccessPriority_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 2, 4, 1, 1),
    _Dot1dPortOutboundAccessPriority_Type()
)
dot1dPortOutboundAccessPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dPortOutboundAccessPriority.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortOutboundAccessPriority.setDescription("The Outbound Access Priority the received frame is mapped to.")
_Dot1dGarp_ObjectIdentity = ObjectIdentity
dot1dGarp = _Dot1dGarp_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 3)
)
_Dot1dPortGarpTable_Object = MibTable
dot1dPortGarpTable = _Dot1dPortGarpTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 3, 1)
)
if mibBuilder.loadTexts:
    dot1dPortGarpTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortGarpTable.setDescription("A table of GARP control information about every bridge port. This is indexed by dot1dBasePort.")
_Dot1dPortGarpEntry_Object = MibTableRow
dot1dPortGarpEntry = _Dot1dPortGarpEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    dot1dPortGarpEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortGarpEntry.setDescription("GARP control information for a bridge port.")


class _Dot1dPortGarpJoinTime_Type(TimeInterval):
    """Custom type dot1dPortGarpJoinTime based on TimeInterval"""
    defaultValue = 20


_Dot1dPortGarpJoinTime_Type.__name__ = "TimeInterval"
_Dot1dPortGarpJoinTime_Object = MibTableColumn
dot1dPortGarpJoinTime = _Dot1dPortGarpJoinTime_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 3, 1, 1, 1),
    _Dot1dPortGarpJoinTime_Type()
)
dot1dPortGarpJoinTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dPortGarpJoinTime.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortGarpJoinTime.setDescription("The GARP Join time, in centiseconds.")


class _Dot1dPortGarpLeaveTime_Type(TimeInterval):
    """Custom type dot1dPortGarpLeaveTime based on TimeInterval"""
    defaultValue = 60


_Dot1dPortGarpLeaveTime_Type.__name__ = "TimeInterval"
_Dot1dPortGarpLeaveTime_Object = MibTableColumn
dot1dPortGarpLeaveTime = _Dot1dPortGarpLeaveTime_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 3, 1, 1, 2),
    _Dot1dPortGarpLeaveTime_Type()
)
dot1dPortGarpLeaveTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dPortGarpLeaveTime.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortGarpLeaveTime.setDescription("The GARP Leave time, in centiseconds.")


class _Dot1dPortGarpLeaveAllTime_Type(TimeInterval):
    """Custom type dot1dPortGarpLeaveAllTime based on TimeInterval"""
    defaultValue = 1000


_Dot1dPortGarpLeaveAllTime_Type.__name__ = "TimeInterval"
_Dot1dPortGarpLeaveAllTime_Object = MibTableColumn
dot1dPortGarpLeaveAllTime = _Dot1dPortGarpLeaveAllTime_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 3, 1, 1, 3),
    _Dot1dPortGarpLeaveAllTime_Type()
)
dot1dPortGarpLeaveAllTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dPortGarpLeaveAllTime.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortGarpLeaveAllTime.setDescription("The GARP LeaveAll time, in centiseconds.")
_Dot1dGmrp_ObjectIdentity = ObjectIdentity
dot1dGmrp = _Dot1dGmrp_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 4)
)
_Dot1dPortGmrpTable_Object = MibTable
dot1dPortGmrpTable = _Dot1dPortGmrpTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 4, 1)
)
if mibBuilder.loadTexts:
    dot1dPortGmrpTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortGmrpTable.setDescription("A table of GMRP control and status information about every bridge port. Augments the dot1dBasePortTable.")
_Dot1dPortGmrpEntry_Object = MibTableRow
dot1dPortGmrpEntry = _Dot1dPortGmrpEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 4, 1, 1)
)
if mibBuilder.loadTexts:
    dot1dPortGmrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortGmrpEntry.setDescription("GMRP control and status information for a bridge port.")


class _Dot1dPortGmrpStatus_Type(EnabledStatus):
    """Custom type dot1dPortGmrpStatus based on EnabledStatus"""
    defaultValue = 1


_Dot1dPortGmrpStatus_Type.__name__ = "EnabledStatus"
_Dot1dPortGmrpStatus_Object = MibTableColumn
dot1dPortGmrpStatus = _Dot1dPortGmrpStatus_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 4, 1, 1, 1),
    _Dot1dPortGmrpStatus_Type()
)
dot1dPortGmrpStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dPortGmrpStatus.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortGmrpStatus.setDescription("The administrative state of GMRP operation on this port. The value enabled(1) indicates that GMRP is enabled on this port in all VLANs as long as dot1dGmrpStatus is also enabled(1). A value of disabled(2) indicates that GMRP is disabled on this port in all VLANs: any GMRP packets received will be silently discarded and no GMRP registrations will be propagated from other ports. Setting this to a value of enabled(1) will be stored by the agent but will only take effect on the GMRP protocol operation if dot1dGmrpStatus also indicates the value enabled(1). This object affects all GMRP Applicant and Registrar state machines on this port. A transition from disabled(2) to enabled(1) will cause a reset of all GMRP state machines on this port.")
_Dot1dPortGmrpFailedRegistrations_Type = Counter32
_Dot1dPortGmrpFailedRegistrations_Object = MibTableColumn
dot1dPortGmrpFailedRegistrations = _Dot1dPortGmrpFailedRegistrations_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 4, 1, 1, 2),
    _Dot1dPortGmrpFailedRegistrations_Type()
)
dot1dPortGmrpFailedRegistrations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dPortGmrpFailedRegistrations.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortGmrpFailedRegistrations.setDescription("The total number of failed GMRP registrations, for any reason, in all VLANs, on this port.")
_Dot1dPortGmrpLastPduOrigin_Type = MacAddress
_Dot1dPortGmrpLastPduOrigin_Object = MibTableColumn
dot1dPortGmrpLastPduOrigin = _Dot1dPortGmrpLastPduOrigin_Object(
    (1, 3, 6, 1, 2, 1, 17, 6, 1, 4, 1, 1, 3),
    _Dot1dPortGmrpLastPduOrigin_Type()
)
dot1dPortGmrpLastPduOrigin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dPortGmrpLastPduOrigin.setStatus("current")
if mibBuilder.loadTexts:
    dot1dPortGmrpLastPduOrigin.setDescription("The Source MAC Address of the last GMRP message received on this port.")
_PBridgeConformance_ObjectIdentity = ObjectIdentity
pBridgeConformance = _PBridgeConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 6, 2)
)
_PBridgeGroups_ObjectIdentity = ObjectIdentity
pBridgeGroups = _PBridgeGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1)
)
_PBridgeCompliances_ObjectIdentity = ObjectIdentity
pBridgeCompliances = _PBridgeCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 2)
)
dot1dBasePortEntry.registerAugmentions(
    ("P-BRIDGE-MIB",
     "dot1dPortCapabilitiesEntry")
)
dot1dPortCapabilitiesEntry.setIndexNames(*dot1dBasePortEntry.getIndexNames())
dot1dBasePortEntry.registerAugmentions(
    ("P-BRIDGE-MIB",
     "dot1dPortPriorityEntry")
)
dot1dPortPriorityEntry.setIndexNames(*dot1dBasePortEntry.getIndexNames())
dot1dBasePortEntry.registerAugmentions(
    ("P-BRIDGE-MIB",
     "dot1dPortGarpEntry")
)
dot1dPortGarpEntry.setIndexNames(*dot1dBasePortEntry.getIndexNames())
dot1dBasePortEntry.registerAugmentions(
    ("P-BRIDGE-MIB",
     "dot1dPortGmrpEntry")
)
dot1dPortGmrpEntry.setIndexNames(*dot1dBasePortEntry.getIndexNames())

# Managed Objects groups

pBridgeExtCapGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 1)
)
pBridgeExtCapGroup.setObjects(
      *(("P-BRIDGE-MIB", "dot1dDeviceCapabilities"),
        ("P-BRIDGE-MIB", "dot1dPortCapabilities"))
)
if mibBuilder.loadTexts:
    pBridgeExtCapGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgeExtCapGroup.setDescription("A collection of objects indicating the optional capabilites of the device.")

pBridgeDeviceGmrpGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 2)
)
pBridgeDeviceGmrpGroup.setObjects(
    ("P-BRIDGE-MIB", "dot1dGmrpStatus")
)
if mibBuilder.loadTexts:
    pBridgeDeviceGmrpGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgeDeviceGmrpGroup.setDescription("A collection of objects providing device-level control for the Multicast Filtering extended bridge services.")

pBridgeDevicePriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 3)
)
pBridgeDevicePriorityGroup.setObjects(
    ("P-BRIDGE-MIB", "dot1dTrafficClassesEnabled")
)
if mibBuilder.loadTexts:
    pBridgeDevicePriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgeDevicePriorityGroup.setDescription("A collection of objects providing device-level control for the Priority services.")

pBridgeDefaultPriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 4)
)
pBridgeDefaultPriorityGroup.setObjects(
    ("P-BRIDGE-MIB", "dot1dPortDefaultUserPriority")
)
if mibBuilder.loadTexts:
    pBridgeDefaultPriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgeDefaultPriorityGroup.setDescription("A collection of objects defining the User Priority applicable to each port for media which do not support native User Priority.")

pBridgeRegenPriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 5)
)
pBridgeRegenPriorityGroup.setObjects(
    ("P-BRIDGE-MIB", "dot1dRegenUserPriority")
)
if mibBuilder.loadTexts:
    pBridgeRegenPriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgeRegenPriorityGroup.setDescription("A collection of objects defining the User Priorities applicable to each port for media which support native User Priority.")

pBridgePriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 6)
)
pBridgePriorityGroup.setObjects(
      *(("P-BRIDGE-MIB", "dot1dPortNumTrafficClasses"),
        ("P-BRIDGE-MIB", "dot1dTrafficClass"))
)
if mibBuilder.loadTexts:
    pBridgePriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgePriorityGroup.setDescription("A collection of objects defining the traffic classes within a bridge for each evaluated User Priority.")

pBridgeAccessPriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 7)
)
pBridgeAccessPriorityGroup.setObjects(
    ("P-BRIDGE-MIB", "dot1dPortOutboundAccessPriority")
)
if mibBuilder.loadTexts:
    pBridgeAccessPriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgeAccessPriorityGroup.setDescription("A collection of objects defining the media dependent outbound access level for each priority.")

pBridgePortGarpGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 8)
)
pBridgePortGarpGroup.setObjects(
      *(("P-BRIDGE-MIB", "dot1dPortGarpJoinTime"),
        ("P-BRIDGE-MIB", "dot1dPortGarpLeaveTime"),
        ("P-BRIDGE-MIB", "dot1dPortGarpLeaveAllTime"))
)
if mibBuilder.loadTexts:
    pBridgePortGarpGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgePortGarpGroup.setDescription("A collection of objects providing port level control and status information for GARP operation.")

pBridgePortGmrpGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 9)
)
pBridgePortGmrpGroup.setObjects(
      *(("P-BRIDGE-MIB", "dot1dPortGmrpStatus"),
        ("P-BRIDGE-MIB", "dot1dPortGmrpFailedRegistrations"),
        ("P-BRIDGE-MIB", "dot1dPortGmrpLastPduOrigin"))
)
if mibBuilder.loadTexts:
    pBridgePortGmrpGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgePortGmrpGroup.setDescription("A collection of objects providing port level control and status information for GMRP operation.")

pBridgeHCPortGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 10)
)
pBridgeHCPortGroup.setObjects(
      *(("P-BRIDGE-MIB", "dot1dTpHCPortInFrames"),
        ("P-BRIDGE-MIB", "dot1dTpHCPortOutFrames"),
        ("P-BRIDGE-MIB", "dot1dTpHCPortInDiscards"))
)
if mibBuilder.loadTexts:
    pBridgeHCPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgeHCPortGroup.setDescription("A collection of objects providing 64-bit statistics counters for high capacity bridge ports.")

pBridgePortOverflowGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 1, 11)
)
pBridgePortOverflowGroup.setObjects(
      *(("P-BRIDGE-MIB", "dot1dTpPortInOverflowFrames"),
        ("P-BRIDGE-MIB", "dot1dTpPortOutOverflowFrames"),
        ("P-BRIDGE-MIB", "dot1dTpPortInOverflowDiscards"))
)
if mibBuilder.loadTexts:
    pBridgePortOverflowGroup.setStatus("current")
if mibBuilder.loadTexts:
    pBridgePortOverflowGroup.setDescription("A collection of objects providing overflow statistics counters for high capacity bridge ports.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

pBridgeCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 17, 6, 2, 2, 1)
)
pBridgeCompliance.setObjects(
      *(("P-BRIDGE-MIB", "pBridgeExtCapGroup"),
        ("P-BRIDGE-MIB", "pBridgeDeviceGmrpGroup"),
        ("P-BRIDGE-MIB", "pBridgeDevicePriorityGroup"),
        ("P-BRIDGE-MIB", "pBridgeDefaultPriorityGroup"),
        ("P-BRIDGE-MIB", "pBridgeRegenPriorityGroup"),
        ("P-BRIDGE-MIB", "pBridgePriorityGroup"),
        ("P-BRIDGE-MIB", "pBridgeAccessPriorityGroup"),
        ("P-BRIDGE-MIB", "pBridgePortGarpGroup"),
        ("P-BRIDGE-MIB", "pBridgePortGmrpGroup"),
        ("P-BRIDGE-MIB", "pBridgeHCPortGroup"),
        ("P-BRIDGE-MIB", "pBridgePortOverflowGroup"))
)
if mibBuilder.loadTexts:
    pBridgeCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pBridgeCompliance.setDescription("The compliance statement for device support of Priority and Multicast Filtering extended bridging services.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "P-BRIDGE-MIB",
    **{"EnabledStatus": EnabledStatus,
       "dot1dTpHCPortTable": dot1dTpHCPortTable,
       "dot1dTpHCPortEntry": dot1dTpHCPortEntry,
       "dot1dTpHCPortInFrames": dot1dTpHCPortInFrames,
       "dot1dTpHCPortOutFrames": dot1dTpHCPortOutFrames,
       "dot1dTpHCPortInDiscards": dot1dTpHCPortInDiscards,
       "dot1dTpPortOverflowTable": dot1dTpPortOverflowTable,
       "dot1dTpPortOverflowEntry": dot1dTpPortOverflowEntry,
       "dot1dTpPortInOverflowFrames": dot1dTpPortInOverflowFrames,
       "dot1dTpPortOutOverflowFrames": dot1dTpPortOutOverflowFrames,
       "dot1dTpPortInOverflowDiscards": dot1dTpPortInOverflowDiscards,
       "pBridgeMIB": pBridgeMIB,
       "pBridgeMIBObjects": pBridgeMIBObjects,
       "dot1dExtBase": dot1dExtBase,
       "dot1dDeviceCapabilities": dot1dDeviceCapabilities,
       "dot1dTrafficClassesEnabled": dot1dTrafficClassesEnabled,
       "dot1dGmrpStatus": dot1dGmrpStatus,
       "dot1dPortCapabilitiesTable": dot1dPortCapabilitiesTable,
       "dot1dPortCapabilitiesEntry": dot1dPortCapabilitiesEntry,
       "dot1dPortCapabilities": dot1dPortCapabilities,
       "dot1dPriority": dot1dPriority,
       "dot1dPortPriorityTable": dot1dPortPriorityTable,
       "dot1dPortPriorityEntry": dot1dPortPriorityEntry,
       "dot1dPortDefaultUserPriority": dot1dPortDefaultUserPriority,
       "dot1dPortNumTrafficClasses": dot1dPortNumTrafficClasses,
       "dot1dUserPriorityRegenTable": dot1dUserPriorityRegenTable,
       "dot1dUserPriorityRegenEntry": dot1dUserPriorityRegenEntry,
       "dot1dUserPriority": dot1dUserPriority,
       "dot1dRegenUserPriority": dot1dRegenUserPriority,
       "dot1dTrafficClassTable": dot1dTrafficClassTable,
       "dot1dTrafficClassEntry": dot1dTrafficClassEntry,
       "dot1dTrafficClassPriority": dot1dTrafficClassPriority,
       "dot1dTrafficClass": dot1dTrafficClass,
       "dot1dPortOutboundAccessPriorityTable": dot1dPortOutboundAccessPriorityTable,
       "dot1dPortOutboundAccessPriorityEntry": dot1dPortOutboundAccessPriorityEntry,
       "dot1dPortOutboundAccessPriority": dot1dPortOutboundAccessPriority,
       "dot1dGarp": dot1dGarp,
       "dot1dPortGarpTable": dot1dPortGarpTable,
       "dot1dPortGarpEntry": dot1dPortGarpEntry,
       "dot1dPortGarpJoinTime": dot1dPortGarpJoinTime,
       "dot1dPortGarpLeaveTime": dot1dPortGarpLeaveTime,
       "dot1dPortGarpLeaveAllTime": dot1dPortGarpLeaveAllTime,
       "dot1dGmrp": dot1dGmrp,
       "dot1dPortGmrpTable": dot1dPortGmrpTable,
       "dot1dPortGmrpEntry": dot1dPortGmrpEntry,
       "dot1dPortGmrpStatus": dot1dPortGmrpStatus,
       "dot1dPortGmrpFailedRegistrations": dot1dPortGmrpFailedRegistrations,
       "dot1dPortGmrpLastPduOrigin": dot1dPortGmrpLastPduOrigin,
       "pBridgeConformance": pBridgeConformance,
       "pBridgeGroups": pBridgeGroups,
       "pBridgeExtCapGroup": pBridgeExtCapGroup,
       "pBridgeDeviceGmrpGroup": pBridgeDeviceGmrpGroup,
       "pBridgeDevicePriorityGroup": pBridgeDevicePriorityGroup,
       "pBridgeDefaultPriorityGroup": pBridgeDefaultPriorityGroup,
       "pBridgeRegenPriorityGroup": pBridgeRegenPriorityGroup,
       "pBridgePriorityGroup": pBridgePriorityGroup,
       "pBridgeAccessPriorityGroup": pBridgeAccessPriorityGroup,
       "pBridgePortGarpGroup": pBridgePortGarpGroup,
       "pBridgePortGmrpGroup": pBridgePortGmrpGroup,
       "pBridgeHCPortGroup": pBridgeHCPortGroup,
       "pBridgePortOverflowGroup": pBridgePortOverflowGroup,
       "pBridgeCompliances": pBridgeCompliances,
       "pBridgeCompliance": pBridgeCompliance}
)
