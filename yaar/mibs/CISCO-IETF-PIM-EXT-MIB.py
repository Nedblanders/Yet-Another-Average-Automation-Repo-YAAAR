# SNMP MIB module (CISCO-IETF-PIM-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-PIM-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:33:25 2026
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

(cPimCRPEntry,
 cPimIfEntry,
 cPimIfStatus,
 cPimInetMRouteEntry,
 cPimInetMRouteNextHopEntry,
 cPimNbrAddress,
 cPimNbrAddressType,
 cPimNbrEntry,
 cPimNbrIfIndex) = mibBuilder.importSymbols(
    "CISCO-IETF-PIM-MIB",
    "cPimCRPEntry",
    "cPimIfEntry",
    "cPimIfStatus",
    "cPimInetMRouteEntry",
    "cPimInetMRouteNextHopEntry",
    "cPimNbrAddress",
    "cPimNbrAddressType",
    "cPimNbrEntry",
    "cPimNbrIfIndex")

(cpimRPMappingChangeType,) = mibBuilder.importSymbols(
    "CISCO-PIM-MIB",
    "cpimRPMappingChangeType")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(IANAipMRouteProtocol,) = mibBuilder.importSymbols(
    "IANA-RTPROTO-MIB",
    "IANAipMRouteProtocol")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType")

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

ciscoIetfPimExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 120)
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtMIB.setRevisions(
        ("2014-06-12 00:00",
         "2006-08-25 00:00",
         "2005-02-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIetfPimExtMIB.setLastUpdated("201406120000Z")
if mibBuilder.loadTexts:
    ciscoIetfPimExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIetfPimExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-ipmulticast@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfPimExtMIB.setDescription("The MIB module which extends PIM management capabilities defined in CISCO-IETF-PIM-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIetfPimExtNotifs_ObjectIdentity = ObjectIdentity
ciscoIetfPimExtNotifs = _CiscoIetfPimExtNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 0)
)
_CiscoIetfPimExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIetfPimExtMIBObjects = _CiscoIetfPimExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1)
)
_CiscoPimExt_ObjectIdentity = ObjectIdentity
ciscoPimExt = _CiscoPimExt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1)
)
_CpimExtIfTable_Object = MibTable
cpimExtIfTable = _CpimExtIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cpimExtIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfTable.setDescription("The (conceptual) table listing the router's PIM interfaces. IGMP and PIM are enabled on all interfaces listed in this table. This table is augmented to cPimIfTable")
_CpimExtIfEntry_Object = MibTableRow
cpimExtIfEntry = _CpimExtIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cpimExtIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfEntry.setDescription("An entry (conceptual row) in the cpimExtIfTable. Each entry represents multicast related interface configuration and operational states. An interface can have more than one type of Inet address family enabled and there will be one entry per interface and address family version")


class _CpimExtIfTrigHelloInterval_Type(Unsigned32):
    """Custom type cpimExtIfTrigHelloInterval based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtIfTrigHelloInterval_Type.__name__ = "Unsigned32"
_CpimExtIfTrigHelloInterval_Object = MibTableColumn
cpimExtIfTrigHelloInterval = _CpimExtIfTrigHelloInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 1),
    _CpimExtIfTrigHelloInterval_Type()
)
cpimExtIfTrigHelloInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfTrigHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfTrigHelloInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cpimExtIfTrigHelloInterval.setDescription("The maximum time before a triggered PIM Hello message is transmitted on this interface.")


class _CpimExtIfHelloHoldtime_Type(Unsigned32):
    """Custom type cpimExtIfHelloHoldtime based on Unsigned32"""
    defaultValue = 105

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtIfHelloHoldtime_Type.__name__ = "Unsigned32"
_CpimExtIfHelloHoldtime_Object = MibTableColumn
cpimExtIfHelloHoldtime = _CpimExtIfHelloHoldtime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 2),
    _CpimExtIfHelloHoldtime_Type()
)
cpimExtIfHelloHoldtime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfHelloHoldtime.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfHelloHoldtime.setUnits("seconds")
if mibBuilder.loadTexts:
    cpimExtIfHelloHoldtime.setDescription("The value set in the Holdtime field of Hello messages transmitted on this interface. This should be 3.5 times the value of cPimInterfaceHelloInterval.")


class _CpimExtIfLanPruneDelay_Type(Bits):
    """Custom type cpimExtIfLanPruneDelay based on Bits"""
    defaultBinValue = "01"

    namedValues = NamedValues(
        *(("off", 0),
          ("on", 1))
    )

_CpimExtIfLanPruneDelay_Type.__name__ = "Bits"
_CpimExtIfLanPruneDelay_Object = MibTableColumn
cpimExtIfLanPruneDelay = _CpimExtIfLanPruneDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 3),
    _CpimExtIfLanPruneDelay_Type()
)
cpimExtIfLanPruneDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfLanPruneDelay.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfLanPruneDelay.setDescription("Turns the LAN Prune Delay Option off and on on this interface.")


class _CpimExtIfPropagationDelay_Type(Unsigned32):
    """Custom type cpimExtIfPropagationDelay based on Unsigned32"""
    defaultValue = 500

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CpimExtIfPropagationDelay_Type.__name__ = "Unsigned32"
_CpimExtIfPropagationDelay_Object = MibTableColumn
cpimExtIfPropagationDelay = _CpimExtIfPropagationDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 4),
    _CpimExtIfPropagationDelay_Type()
)
cpimExtIfPropagationDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfPropagationDelay.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfPropagationDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cpimExtIfPropagationDelay.setDescription("The value inserted into the LAN Prune Delay field of a LAN Prune Delay option on this interface.")


class _CpimExtIfOverrideInterval_Type(Unsigned32):
    """Custom type cpimExtIfOverrideInterval based on Unsigned32"""
    defaultValue = 2500

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtIfOverrideInterval_Type.__name__ = "Unsigned32"
_CpimExtIfOverrideInterval_Object = MibTableColumn
cpimExtIfOverrideInterval = _CpimExtIfOverrideInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 5),
    _CpimExtIfOverrideInterval_Type()
)
cpimExtIfOverrideInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfOverrideInterval.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfOverrideInterval.setDescription("The value inserted into the Override Interval field of a LAN Prune Delay option on this interface.")


class _CpimExtIfGenerationID_Type(Bits):
    """Custom type cpimExtIfGenerationID based on Bits"""
    defaultBinValue = "1"

    namedValues = NamedValues(
        *(("off", 0),
          ("on", 1))
    )

_CpimExtIfGenerationID_Type.__name__ = "Bits"
_CpimExtIfGenerationID_Object = MibTableColumn
cpimExtIfGenerationID = _CpimExtIfGenerationID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 6),
    _CpimExtIfGenerationID_Type()
)
cpimExtIfGenerationID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfGenerationID.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfGenerationID.setReference("RFC3973 Section 4.7.5.3")
if mibBuilder.loadTexts:
    cpimExtIfGenerationID.setDescription("Turns the Generation ID Option off and on on this interface. Generation ID is a random value for the interface and is used to determine neighbor restart")


class _CpimExtIfJoinPruneHoldtime_Type(Unsigned32):
    """Custom type cpimExtIfJoinPruneHoldtime based on Unsigned32"""
    defaultValue = 210

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtIfJoinPruneHoldtime_Type.__name__ = "Unsigned32"
_CpimExtIfJoinPruneHoldtime_Object = MibTableColumn
cpimExtIfJoinPruneHoldtime = _CpimExtIfJoinPruneHoldtime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 7),
    _CpimExtIfJoinPruneHoldtime_Type()
)
cpimExtIfJoinPruneHoldtime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfJoinPruneHoldtime.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfJoinPruneHoldtime.setUnits("seconds")
if mibBuilder.loadTexts:
    cpimExtIfJoinPruneHoldtime.setDescription("The value inserted into the Holdtime field of a Join/ Prune message sent on this interface. The value should be 3.5 times cPimInterfaceJoinPruneInterval.")


class _CpimExtIfGraftRetryInterval_Type(Unsigned32):
    """Custom type cpimExtIfGraftRetryInterval based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtIfGraftRetryInterval_Type.__name__ = "Unsigned32"
_CpimExtIfGraftRetryInterval_Object = MibTableColumn
cpimExtIfGraftRetryInterval = _CpimExtIfGraftRetryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 8),
    _CpimExtIfGraftRetryInterval_Type()
)
cpimExtIfGraftRetryInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfGraftRetryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfGraftRetryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cpimExtIfGraftRetryInterval.setDescription("The interval a PIM router waits for a Graft Ack before resending a Graft on this interface.")


class _CpimExtIfMaxGraftRetries_Type(Unsigned32):
    """Custom type cpimExtIfMaxGraftRetries based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CpimExtIfMaxGraftRetries_Type.__name__ = "Unsigned32"
_CpimExtIfMaxGraftRetries_Object = MibTableColumn
cpimExtIfMaxGraftRetries = _CpimExtIfMaxGraftRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 9),
    _CpimExtIfMaxGraftRetries_Type()
)
cpimExtIfMaxGraftRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfMaxGraftRetries.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfMaxGraftRetries.setDescription("The maximum number of times this router will resend a Graft on this interface.")


class _CpimExtIfSRTTLThreshold_Type(Unsigned32):
    """Custom type cpimExtIfSRTTLThreshold based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CpimExtIfSRTTLThreshold_Type.__name__ = "Unsigned32"
_CpimExtIfSRTTLThreshold_Object = MibTableColumn
cpimExtIfSRTTLThreshold = _CpimExtIfSRTTLThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 10),
    _CpimExtIfSRTTLThreshold_Type()
)
cpimExtIfSRTTLThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfSRTTLThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfSRTTLThreshold.setDescription("The Time To Live in a PIM-DM State Refresh message at which it is not forwarded on this interface.")
_CpimExtIfLanDelayEnabled_Type = TruthValue
_CpimExtIfLanDelayEnabled_Object = MibTableColumn
cpimExtIfLanDelayEnabled = _CpimExtIfLanDelayEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 11),
    _CpimExtIfLanDelayEnabled_Type()
)
cpimExtIfLanDelayEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtIfLanDelayEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfLanDelayEnabled.setDescription("Evaluates to 'true' if all routers on this interface are using the LAN Prune Delay Option.")
_CpimExtIfSRCapable_Type = TruthValue
_CpimExtIfSRCapable_Object = MibTableColumn
cpimExtIfSRCapable = _CpimExtIfSRCapable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 12),
    _CpimExtIfSRCapable_Type()
)
cpimExtIfSRCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtIfSRCapable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfSRCapable.setDescription("Evaluates to 'true' if all routers on this interface are using the State Refresh Capable Option.")


class _CpimExtIfDRPriority_Type(Unsigned32):
    """Custom type cpimExtIfDRPriority based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CpimExtIfDRPriority_Type.__name__ = "Unsigned32"
_CpimExtIfDRPriority_Object = MibTableColumn
cpimExtIfDRPriority = _CpimExtIfDRPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 13),
    _CpimExtIfDRPriority_Type()
)
cpimExtIfDRPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfDRPriority.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfDRPriority.setDescription("The Designater Router Priority inserted into the DR priority option on this interface.")
_CpimExtIfBidirCapable_Type = TruthValue
_CpimExtIfBidirCapable_Object = MibTableColumn
cpimExtIfBidirCapable = _CpimExtIfBidirCapable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 14),
    _CpimExtIfBidirCapable_Type()
)
cpimExtIfBidirCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtIfBidirCapable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfBidirCapable.setDescription("Evaluates to 'true' if all routers on this interface are using the Bidirectional-PIM Capable Option.")


class _CpimExtIfBSRBorder_Type(TruthValue):
    """Custom type cpimExtIfBSRBorder based on TruthValue"""
    defaultValue = 2


_CpimExtIfBSRBorder_Type.__name__ = "TruthValue"
_CpimExtIfBSRBorder_Object = MibTableColumn
cpimExtIfBSRBorder = _CpimExtIfBSRBorder_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 1, 1, 15),
    _CpimExtIfBSRBorder_Type()
)
cpimExtIfBSRBorder.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtIfBSRBorder.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtIfBSRBorder.setDescription("This object denotes whether this interface acts as the border for all BSR messages for all groups with any scope.")
_CpimExtNbrTable_Object = MibTable
cpimExtNbrTable = _CpimExtNbrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cpimExtNbrTable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrTable.setDescription("The (conceptual) table listing the router's PIM neighbors. This table is augmented to cPimNbrTable")
_CpimExtNbrEntry_Object = MibTableRow
cpimExtNbrEntry = _CpimExtNbrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cpimExtNbrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrEntry.setDescription("An entry (conceptual row) in the cpimExtNbrTable. Each entry is indexed using interface ifIndex though which neighbor is reachable and InetAddress that is used for communicating with this neighbor")


class _CpimExtNbrLANPruneDelay_Type(Unsigned32):
    """Custom type cpimExtNbrLANPruneDelay based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtNbrLANPruneDelay_Type.__name__ = "Unsigned32"
_CpimExtNbrLANPruneDelay_Object = MibTableColumn
cpimExtNbrLANPruneDelay = _CpimExtNbrLANPruneDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 2, 1, 1),
    _CpimExtNbrLANPruneDelay_Type()
)
cpimExtNbrLANPruneDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtNbrLANPruneDelay.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrLANPruneDelay.setDescription("The value of LAN Prune Delay field of the LAN Prune Delay Option received from this neighbor. A value of 0 indicates that no LAN Prune Delay Option was received from this neigbor.")


class _CpimExtNbrOverrideInterval_Type(Unsigned32):
    """Custom type cpimExtNbrOverrideInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtNbrOverrideInterval_Type.__name__ = "Unsigned32"
_CpimExtNbrOverrideInterval_Object = MibTableColumn
cpimExtNbrOverrideInterval = _CpimExtNbrOverrideInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 2, 1, 2),
    _CpimExtNbrOverrideInterval_Type()
)
cpimExtNbrOverrideInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtNbrOverrideInterval.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrOverrideInterval.setDescription("The value of Override Interval field of the LAN Prune Delay Option received from this neighbor. A value of 0 indicates that no LAN Prune Delay Option was received from this neighbor.")


class _CpimExtNbrTBit_Type(Bits):
    """Custom type cpimExtNbrTBit based on Bits"""
    namedValues = NamedValues(
        *(("disabled", 0),
          ("enabled", 1))
    )

_CpimExtNbrTBit_Type.__name__ = "Bits"
_CpimExtNbrTBit_Object = MibTableColumn
cpimExtNbrTBit = _CpimExtNbrTBit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 2, 1, 3),
    _CpimExtNbrTBit_Type()
)
cpimExtNbrTBit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtNbrTBit.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrTBit.setDescription("The value of the T bit field of the LAN Prune Delay Option received from this neighbor. The T bit specifies the ability of the neighbor to disable join suppression.")
_CpimExtNbrSRCapable_Type = TruthValue
_CpimExtNbrSRCapable_Object = MibTableColumn
cpimExtNbrSRCapable = _CpimExtNbrSRCapable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 2, 1, 4),
    _CpimExtNbrSRCapable_Type()
)
cpimExtNbrSRCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtNbrSRCapable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrSRCapable.setDescription("Evaluates to 'true' if this neighbor is using the State Refresh Capable Option.")
_CpimExtNbrGenId_Type = Unsigned32
_CpimExtNbrGenId_Object = MibTableColumn
cpimExtNbrGenId = _CpimExtNbrGenId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 2, 1, 5),
    _CpimExtNbrGenId_Type()
)
cpimExtNbrGenId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtNbrGenId.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrGenId.setDescription("The value of the GenerationID received in the Hello from the neighbor.")
_CpimExtNbrBidirCapable_Type = TruthValue
_CpimExtNbrBidirCapable_Object = MibTableColumn
cpimExtNbrBidirCapable = _CpimExtNbrBidirCapable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 2, 1, 6),
    _CpimExtNbrBidirCapable_Type()
)
cpimExtNbrBidirCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtNbrBidirCapable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrBidirCapable.setDescription("Evaluates to 'true' if this neighbor is using the Bidirectional-PIM Capable Option.")
_CpimExtNbrDRPresent_Type = TruthValue
_CpimExtNbrDRPresent_Object = MibTableColumn
cpimExtNbrDRPresent = _CpimExtNbrDRPresent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 2, 1, 7),
    _CpimExtNbrDRPresent_Type()
)
cpimExtNbrDRPresent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtNbrDRPresent.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrDRPresent.setDescription("Evaluates to 'true' if this neighbor is using the Designated Router Option.")


class _CpimExtNbrDRPriority_Type(Unsigned32):
    """Custom type cpimExtNbrDRPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtNbrDRPriority_Type.__name__ = "Unsigned32"
_CpimExtNbrDRPriority_Object = MibTableColumn
cpimExtNbrDRPriority = _CpimExtNbrDRPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 2, 1, 8),
    _CpimExtNbrDRPriority_Type()
)
cpimExtNbrDRPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtNbrDRPriority.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrDRPriority.setDescription("The value of the Designated Router Priority received in the Hello from the neighbor, if the cpimExtNbrDRPresent is 'true'.")
_CpimExtNbrSecAddressTable_Object = MibTable
cpimExtNbrSecAddressTable = _CpimExtNbrSecAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cpimExtNbrSecAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrSecAddressTable.setDescription("The (conceptual) table listing the Secondary InetAddresses advertised by each PIM neighbor (on a subset of the rows of the cPimNbrTable defined in CISCO-IETF-PIM-MIB).")
_CpimExtNbrSecAddressEntry_Object = MibTableRow
cpimExtNbrSecAddressEntry = _CpimExtNbrSecAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 3, 1)
)
cpimExtNbrSecAddressEntry.setIndexNames(
    (0, "CISCO-IETF-PIM-MIB", "cPimNbrIfIndex"),
    (0, "CISCO-IETF-PIM-MIB", "cPimNbrAddressType"),
    (0, "CISCO-IETF-PIM-MIB", "cPimNbrAddress"),
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrSecAddress"),
)
if mibBuilder.loadTexts:
    cpimExtNbrSecAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrSecAddressEntry.setDescription("An entry (conceptual row) in the cPimNbrSecAddressTable. Each entry represents secondary InetAddresses that can be used to reach the corresponding neighbor.")


class _CpimExtNbrSecAddress_Type(InetAddress):
    """Custom type cpimExtNbrSecAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CpimExtNbrSecAddress_Type.__name__ = "InetAddress"
_CpimExtNbrSecAddress_Object = MibTableColumn
cpimExtNbrSecAddress = _CpimExtNbrSecAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 3, 1, 1),
    _CpimExtNbrSecAddress_Type()
)
cpimExtNbrSecAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtNbrSecAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrSecAddress.setDescription("The Secondary Inetddress of the PIM Neighbor. Type of InetAddress presented in this object is same as that of cPimNbrAddressType in INDEX clause")
_CpimExtNbrSecMask_Type = InetAddressPrefixLength
_CpimExtNbrSecMask_Object = MibTableColumn
cpimExtNbrSecMask = _CpimExtNbrSecMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 3, 1, 2),
    _CpimExtNbrSecMask_Type()
)
cpimExtNbrSecMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtNbrSecMask.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtNbrSecMask.setDescription("The network mask for the Inet address presented in cpimExtNbrSecAddress")
_CpimExtMRouteTable_Object = MibTable
cpimExtMRouteTable = _CpimExtMRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cpimExtMRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteTable.setDescription("The (conceptual) table listing PIM-specific information on a subset of the rows of the cIpMRouteTable defined in the IP Multicast MIB. This table is augmented to cPimInetMRouteTable")
_CpimExtMRouteEntry_Object = MibTableRow
cpimExtMRouteEntry = _CpimExtMRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cpimExtMRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteEntry.setDescription("An entry (conceptual row) in the cpimExtIPMRouteTable. There is one entry per entry in the cIpMRouteTable whose incoming interface is running PIM.")


class _CpimExtMRouteRPFNeighbor_Type(InetAddress):
    """Custom type cpimExtMRouteRPFNeighbor based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CpimExtMRouteRPFNeighbor_Type.__name__ = "InetAddress"
_CpimExtMRouteRPFNeighbor_Object = MibTableColumn
cpimExtMRouteRPFNeighbor = _CpimExtMRouteRPFNeighbor_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 4, 1, 1),
    _CpimExtMRouteRPFNeighbor_Type()
)
cpimExtMRouteRPFNeighbor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtMRouteRPFNeighbor.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteRPFNeighbor.setDescription("The Inetaddress of the current RPF neighbor. If there is an upstream Assert Winner, it will be the RPF neighbor. Otherwise, the RPF neighbor will be the next hop indicated by unicast routing. Type of InetAddress presented in this object is same as that of cIpMRouteAddrType in INDEX")
_CpimExtMRouteSourceTimer_Type = TimeTicks
_CpimExtMRouteSourceTimer_Object = MibTableColumn
cpimExtMRouteSourceTimer = _CpimExtMRouteSourceTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 4, 1, 2),
    _CpimExtMRouteSourceTimer_Type()
)
cpimExtMRouteSourceTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtMRouteSourceTimer.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteSourceTimer.setDescription("The time before this router ceases originating State Refresh messages for this route.")


class _CpimExtMRouteOriginatorSRTTL_Type(Unsigned32):
    """Custom type cpimExtMRouteOriginatorSRTTL based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CpimExtMRouteOriginatorSRTTL_Type.__name__ = "Unsigned32"
_CpimExtMRouteOriginatorSRTTL_Object = MibTableColumn
cpimExtMRouteOriginatorSRTTL = _CpimExtMRouteOriginatorSRTTL_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 4, 1, 3),
    _CpimExtMRouteOriginatorSRTTL_Type()
)
cpimExtMRouteOriginatorSRTTL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtMRouteOriginatorSRTTL.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteOriginatorSRTTL.setDescription("The TTL used in State Refresh messages originated by this router for this route.")
_CpimExtMRouteBidirGroup_Type = TruthValue
_CpimExtMRouteBidirGroup_Object = MibTableColumn
cpimExtMRouteBidirGroup = _CpimExtMRouteBidirGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 4, 1, 4),
    _CpimExtMRouteBidirGroup_Type()
)
cpimExtMRouteBidirGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtMRouteBidirGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteBidirGroup.setDescription("Evaluates to 'true' if this entry represents a Bidir-PIM route.")
_CpimExtMRouteNextHopTable_Object = MibTable
cpimExtMRouteNextHopTable = _CpimExtMRouteNextHopTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopTable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopTable.setDescription("The (conceptual) table listing PIM-specific information on a subset of the rows of the cIpMRouteNextHopTable defined in the IP Multicast Routing Table MIB - IPMROUTE-MIB. This table is augmented to cPimInetMRouteNextHopTable")
_CpimExtMRouteNextHopEntry_Object = MibTableRow
cpimExtMRouteNextHopEntry = _CpimExtMRouteNextHopEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopEntry.setDescription("An entry (conceptual row) in the cpimExtMRouteNextHopTable. There is one entry per entry in the cPimInetMRouteNextHopTable whose interface is running PIM and whose cIpMRouteNextHopState is pruned(1).")


class _CpimExtMRouteNextHopAssertWinner_Type(InetAddress):
    """Custom type cpimExtMRouteNextHopAssertWinner based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CpimExtMRouteNextHopAssertWinner_Type.__name__ = "InetAddress"
_CpimExtMRouteNextHopAssertWinner_Object = MibTableColumn
cpimExtMRouteNextHopAssertWinner = _CpimExtMRouteNextHopAssertWinner_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 5, 1, 1),
    _CpimExtMRouteNextHopAssertWinner_Type()
)
cpimExtMRouteNextHopAssertWinner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopAssertWinner.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopAssertWinner.setDescription("The Inetaddress of the Assert Winner. Type of InetAddress presented in this object is same as that of cIpMRouteNextHopAddrType in INDEX")
_CpimExtMRouteNextHopAssertTimer_Type = TimeTicks
_CpimExtMRouteNextHopAssertTimer_Object = MibTableColumn
cpimExtMRouteNextHopAssertTimer = _CpimExtMRouteNextHopAssertTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 5, 1, 2),
    _CpimExtMRouteNextHopAssertTimer_Type()
)
cpimExtMRouteNextHopAssertTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopAssertTimer.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopAssertTimer.setDescription("The time remaining before the PIM router leaves the current Assert state. A value of 0 indicates that the router is in the No Info state.")


class _CpimExtMRouteNextHopAssertMetric_Type(Unsigned32):
    """Custom type cpimExtMRouteNextHopAssertMetric based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtMRouteNextHopAssertMetric_Type.__name__ = "Unsigned32"
_CpimExtMRouteNextHopAssertMetric_Object = MibTableColumn
cpimExtMRouteNextHopAssertMetric = _CpimExtMRouteNextHopAssertMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 5, 1, 3),
    _CpimExtMRouteNextHopAssertMetric_Type()
)
cpimExtMRouteNextHopAssertMetric.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopAssertMetric.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopAssertMetric.setDescription("The metric advertised by the Assert Winner.")


class _CpimExtMRouteNextHopAsrtMtrcPref_Type(Unsigned32):
    """Custom type cpimExtMRouteNextHopAsrtMtrcPref based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtMRouteNextHopAsrtMtrcPref_Type.__name__ = "Unsigned32"
_CpimExtMRouteNextHopAsrtMtrcPref_Object = MibTableColumn
cpimExtMRouteNextHopAsrtMtrcPref = _CpimExtMRouteNextHopAsrtMtrcPref_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 5, 1, 4),
    _CpimExtMRouteNextHopAsrtMtrcPref_Type()
)
cpimExtMRouteNextHopAsrtMtrcPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopAsrtMtrcPref.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopAsrtMtrcPref.setDescription("The metric preference advertised by the Assert Winner.")
_CpimExtMRouteNextHopJoinPruneTmr_Type = TimeTicks
_CpimExtMRouteNextHopJoinPruneTmr_Object = MibTableColumn
cpimExtMRouteNextHopJoinPruneTmr = _CpimExtMRouteNextHopJoinPruneTmr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 5, 1, 5),
    _CpimExtMRouteNextHopJoinPruneTmr_Type()
)
cpimExtMRouteNextHopJoinPruneTmr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopJoinPruneTmr.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtMRouteNextHopJoinPruneTmr.setDescription("The time remaining before the PIM router reverts to default operation on this interface. PIM-SM will cease forwarding, PIM-DM will resume forwarding.")
_CpimExtBidirDFTable_Object = MibTable
cpimExtBidirDFTable = _CpimExtBidirDFTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cpimExtBidirDFTable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFTable.setDescription("The (conceptual) table listing the Per-RP DF (Designated Forwarder) Election state for each interface for all the RPs in Bidir mode.")
_CpimExtBidirDFEntry_Object = MibTableRow
cpimExtBidirDFEntry = _CpimExtBidirDFEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6, 1)
)
cpimExtBidirDFEntry.setIndexNames(
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtBidirDFRPAddressType"),
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtBidirDFRPAddress"),
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtBidirDFIfIndex"),
)
if mibBuilder.loadTexts:
    cpimExtBidirDFEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFEntry.setDescription("An entry (conceptual row) in the cpimExtBidirDFTable. Each entry represents details about DF winner for each RP per interface.")
_CpimExtBidirDFIfIndex_Type = InterfaceIndex
_CpimExtBidirDFIfIndex_Object = MibTableColumn
cpimExtBidirDFIfIndex = _CpimExtBidirDFIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6, 1, 1),
    _CpimExtBidirDFIfIndex_Type()
)
cpimExtBidirDFIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpimExtBidirDFIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFIfIndex.setDescription("The value of ifIndex for the interface for which the DF state is being maintained.")
_CpimExtBidirDFRPAddressType_Type = InetAddressType
_CpimExtBidirDFRPAddressType_Object = MibTableColumn
cpimExtBidirDFRPAddressType = _CpimExtBidirDFRPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6, 1, 2),
    _CpimExtBidirDFRPAddressType_Type()
)
cpimExtBidirDFRPAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpimExtBidirDFRPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFRPAddressType.setDescription("The type of Inetaddress of the RP for which the DF state is being maintained.")


class _CpimExtBidirDFRPAddress_Type(InetAddress):
    """Custom type cpimExtBidirDFRPAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CpimExtBidirDFRPAddress_Type.__name__ = "InetAddress"
_CpimExtBidirDFRPAddress_Object = MibTableColumn
cpimExtBidirDFRPAddress = _CpimExtBidirDFRPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6, 1, 3),
    _CpimExtBidirDFRPAddress_Type()
)
cpimExtBidirDFRPAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpimExtBidirDFRPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFRPAddress.setDescription("The Inetaddress of the RP for which the DF state is being maintained. Type of InetAddress presented in this object is same as that of cpimExtBidirDFRPAddressType in INDEX clause")


class _CpimExtBidirDFWinnerAddress_Type(InetAddress):
    """Custom type cpimExtBidirDFWinnerAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CpimExtBidirDFWinnerAddress_Type.__name__ = "InetAddress"
_CpimExtBidirDFWinnerAddress_Object = MibTableColumn
cpimExtBidirDFWinnerAddress = _CpimExtBidirDFWinnerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6, 1, 4),
    _CpimExtBidirDFWinnerAddress_Type()
)
cpimExtBidirDFWinnerAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtBidirDFWinnerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFWinnerAddress.setDescription("The Inetaddress of the winner of the DF Election process. Type of InetAddress presented in this object is same as that of cpimExtBidirDFRPAddressType in INDEX clause")
_CpimExtBidirDFWinnerUptime_Type = TimeTicks
_CpimExtBidirDFWinnerUptime_Object = MibTableColumn
cpimExtBidirDFWinnerUptime = _CpimExtBidirDFWinnerUptime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6, 1, 5),
    _CpimExtBidirDFWinnerUptime_Type()
)
cpimExtBidirDFWinnerUptime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtBidirDFWinnerUptime.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFWinnerUptime.setDescription("The time interval for which this DF is being used.")


class _CpimExtBidirDFWnrMtrcPref_Type(Unsigned32):
    """Custom type cpimExtBidirDFWnrMtrcPref based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtBidirDFWnrMtrcPref_Type.__name__ = "Unsigned32"
_CpimExtBidirDFWnrMtrcPref_Object = MibTableColumn
cpimExtBidirDFWnrMtrcPref = _CpimExtBidirDFWnrMtrcPref_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6, 1, 6),
    _CpimExtBidirDFWnrMtrcPref_Type()
)
cpimExtBidirDFWnrMtrcPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtBidirDFWnrMtrcPref.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFWnrMtrcPref.setDescription("The metric preference advertised by the DF Winner.")


class _CpimExtBidirDFWinnerMetric_Type(Unsigned32):
    """Custom type cpimExtBidirDFWinnerMetric based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtBidirDFWinnerMetric_Type.__name__ = "Unsigned32"
_CpimExtBidirDFWinnerMetric_Object = MibTableColumn
cpimExtBidirDFWinnerMetric = _CpimExtBidirDFWinnerMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6, 1, 7),
    _CpimExtBidirDFWinnerMetric_Type()
)
cpimExtBidirDFWinnerMetric.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtBidirDFWinnerMetric.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFWinnerMetric.setDescription("The metric advertised by the DF Winner.")


class _CpimExtBidirDFState_Type(Integer32):
    """Custom type cpimExtBidirDFState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("dfOffer", 1),
          ("dfLose", 2),
          ("dfWinner", 3),
          ("dfBackoff", 4))
    )


_CpimExtBidirDFState_Type.__name__ = "Integer32"
_CpimExtBidirDFState_Object = MibTableColumn
cpimExtBidirDFState = _CpimExtBidirDFState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6, 1, 8),
    _CpimExtBidirDFState_Type()
)
cpimExtBidirDFState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtBidirDFState.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFState.setDescription("The state of this interface wrt DF-Election wrt this RP. unknown (0) indicates that there is no election state on the interface. dfOffer (1) indicates the initial election state in which the winner offers its metrics thinking it might eventually become winner. dfLose (2) indicates the state in which the router knows that there either is a different election winner or that no router on the link has a path to the RP. dfWinner (3) indicates the router is the acting DF without any contest. dfBackoff (4) indicates the router is the acting DF but another router has made a bid to take over.")
_CpimExtBidirDFStateTimer_Type = TimeTicks
_CpimExtBidirDFStateTimer_Object = MibTableColumn
cpimExtBidirDFStateTimer = _CpimExtBidirDFStateTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 6, 1, 9),
    _CpimExtBidirDFStateTimer_Type()
)
cpimExtBidirDFStateTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtBidirDFStateTimer.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtBidirDFStateTimer.setDescription("The time remaining before for which the router expires the current DF state represented by cpimExtBidirDFState.")
_CpimExtRPSetTable_Object = MibTable
cpimExtRPSetTable = _CpimExtRPSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7)
)
if mibBuilder.loadTexts:
    cpimExtRPSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetTable.setDescription("The (conceptual) table listing PIM information for available Rendezvous Points (RPs) for IP multicast groups. An entry is learnt from one of {static, bsr, embedded} methods, as defined by the cpimExtRPSetType object. When the cpimExtRPSetType object has a value {static}, the entry is a mapping provided by user-configuration. A value of {embedded} indicates that the RP-address is embedded in the Group-address. When the value is {bsr}, this entry is obtained from received Candidate-RP-Advertisements when the local router is the BSR, and is obtained from received RP-Set messages when the local router is not the BSR.")
_CpimExtRPSetEntry_Object = MibTableRow
cpimExtRPSetEntry = _CpimExtRPSetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1)
)
cpimExtRPSetEntry.setIndexNames(
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetComponent"),
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetAddrType"),
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetGroupAddress"),
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetGroupMask"),
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetType"),
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetProtocol"),
    (0, "CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetAddress"),
)
if mibBuilder.loadTexts:
    cpimExtRPSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetEntry.setDescription("An entry (conceptual row) in the cpimExtRPSetTable. Each entry represents details about RP per multicast group and how it is learned")


class _CpimExtRPSetComponent_Type(Unsigned32):
    """Custom type cpimExtRPSetComponent based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CpimExtRPSetComponent_Type.__name__ = "Unsigned32"
_CpimExtRPSetComponent_Object = MibTableColumn
cpimExtRPSetComponent = _CpimExtRPSetComponent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 1),
    _CpimExtRPSetComponent_Type()
)
cpimExtRPSetComponent.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpimExtRPSetComponent.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetComponent.setDescription("A number uniquely identifying the component. Each protocol instance connected to a separate domain should have a different index value.")
_CpimExtRPSetAddrType_Type = InetAddressType
_CpimExtRPSetAddrType_Object = MibTableColumn
cpimExtRPSetAddrType = _CpimExtRPSetAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 2),
    _CpimExtRPSetAddrType_Type()
)
cpimExtRPSetAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpimExtRPSetAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetAddrType.setDescription("The type of Inetaddress of the IP multicast group.")


class _CpimExtRPSetGroupAddress_Type(InetAddress):
    """Custom type cpimExtRPSetGroupAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CpimExtRPSetGroupAddress_Type.__name__ = "InetAddress"
_CpimExtRPSetGroupAddress_Object = MibTableColumn
cpimExtRPSetGroupAddress = _CpimExtRPSetGroupAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 3),
    _CpimExtRPSetGroupAddress_Type()
)
cpimExtRPSetGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpimExtRPSetGroupAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetGroupAddress.setDescription("The IP multicast group address which, when combined with cpimExtRPSetGroupMask, gives the group prefix for which this entry contains information about the RP. Type of InetAddress presented in this object is same as that of cpimExtRPSetAddrType in INDEX clause")
_CpimExtRPSetGroupMask_Type = InetAddressPrefixLength
_CpimExtRPSetGroupMask_Object = MibTableColumn
cpimExtRPSetGroupMask = _CpimExtRPSetGroupMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 4),
    _CpimExtRPSetGroupMask_Type()
)
cpimExtRPSetGroupMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpimExtRPSetGroupMask.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetGroupMask.setDescription("The multicast group address mask which, when combined with cpimExtRPSetGroupAddress, gives the group prefix for which this entry contains information about the RP.")


class _CpimExtRPSetType_Type(Integer32):
    """Custom type cpimExtRPSetType based on Integer32"""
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
          ("static", 2),
          ("bsr", 3),
          ("embedded", 4),
          ("autorp", 5))
    )


_CpimExtRPSetType_Type.__name__ = "Integer32"
_CpimExtRPSetType_Object = MibTableColumn
cpimExtRPSetType = _CpimExtRPSetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 5),
    _CpimExtRPSetType_Type()
)
cpimExtRPSetType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpimExtRPSetType.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetType.setDescription("This object indicates how the RP was learnt, 'static' means static (2) indicates entry was learnt from local configuration. bsr (3) indicates entry was learnt from BSR RP discovery protocol. embedded (4) indicates entry was learnt from Embedded-RP mechanism where the RP-Address is embedded in the Multicast Group address. autorp (5) indicates entry was learnt from Auto-Rendezvous-Point protocol, a Cisco proprietary protocol to dynamically distribute Group to RP mappings within an autonomous system.")
_CpimExtRPSetProtocol_Type = IANAipMRouteProtocol
_CpimExtRPSetProtocol_Object = MibTableColumn
cpimExtRPSetProtocol = _CpimExtRPSetProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 6),
    _CpimExtRPSetProtocol_Type()
)
cpimExtRPSetProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpimExtRPSetProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetProtocol.setDescription("The multicast routing protocol")


class _CpimExtRPSetAddress_Type(InetAddress):
    """Custom type cpimExtRPSetAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CpimExtRPSetAddress_Type.__name__ = "InetAddress"
_CpimExtRPSetAddress_Object = MibTableColumn
cpimExtRPSetAddress = _CpimExtRPSetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 7),
    _CpimExtRPSetAddress_Type()
)
cpimExtRPSetAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpimExtRPSetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetAddress.setDescription("The Inet Address of the RP. Type of InetAddress presented in this object is same as that of cpimExtRPSetAddrType in INDEX clause")


class _CpimExtRPSetHoldTime_Type(Unsigned32):
    """Custom type cpimExtRPSetHoldTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CpimExtRPSetHoldTime_Type.__name__ = "Unsigned32"
_CpimExtRPSetHoldTime_Object = MibTableColumn
cpimExtRPSetHoldTime = _CpimExtRPSetHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 8),
    _CpimExtRPSetHoldTime_Type()
)
cpimExtRPSetHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtRPSetHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cpimExtRPSetHoldTime.setDescription("The holdtime of the RP entry. In case of 'bsr' cpimExtRPSetType, if the local router is not the BSR, this value is 0.")


class _CpimExtRPSetExpiryTime_Type(Unsigned32):
    """Custom type cpimExtRPSetExpiryTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpimExtRPSetExpiryTime_Type.__name__ = "Unsigned32"
_CpimExtRPSetExpiryTime_Object = MibTableColumn
cpimExtRPSetExpiryTime = _CpimExtRPSetExpiryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 9),
    _CpimExtRPSetExpiryTime_Type()
)
cpimExtRPSetExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtRPSetExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetExpiryTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cpimExtRPSetExpiryTime.setDescription("The minimum time remaining before the RP denoted by this entry will be declared down. In case of 'bsr' cpimExtRPSetType, if the local router is not the BSR, this value is 0.")


class _CpimExtRPSetPriority_Type(Integer32):
    """Custom type cpimExtRPSetPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_CpimExtRPSetPriority_Type.__name__ = "Integer32"
_CpimExtRPSetPriority_Object = MibTableColumn
cpimExtRPSetPriority = _CpimExtRPSetPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 10),
    _CpimExtRPSetPriority_Type()
)
cpimExtRPSetPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtRPSetPriority.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetPriority.setDescription("The RP-priority in the C-RP Advertisements or the RP-Set messages from the BSR (with value 0 denoting the highest priority, default 192). Note that this field is valid only when cPimRPSetType is 'bsr', and for other types, this value will be -1.")
_CpimExtRPSetRPActive_Type = TruthValue
_CpimExtRPSetRPActive_Object = MibTableColumn
cpimExtRPSetRPActive = _CpimExtRPSetRPActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 7, 1, 11),
    _CpimExtRPSetRPActive_Type()
)
cpimExtRPSetRPActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimExtRPSetRPActive.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPSetRPActive.setDescription("Evaluates to 'true' if the RP in this entry is the currently active RP for the group-range.")
_CpimExtCRPTable_Object = MibTable
cpimExtCRPTable = _CpimExtCRPTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 8)
)
if mibBuilder.loadTexts:
    cpimExtCRPTable.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtCRPTable.setDescription("The (conceptual) table listing the IP multicast groups for which the local router is to advertise itself as a Candidate-RP when the value of cPimComponentCRPHoldTime is non-zero. If this table is empty, then the local router will advertise itself as a Candidate-RP for all groups (providing the value of cPimComponentCRPHoldTime is non- zero).")
_CpimExtCRPEntry_Object = MibTableRow
cpimExtCRPEntry = _CpimExtCRPEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cpimExtCRPEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtCRPEntry.setDescription("An entry (conceptual row) in the cpimExtCandidateRPTable. Each entry represents Bidir state of Candidate-RP")


class _CpimExtCRPBidir_Type(TruthValue):
    """Custom type cpimExtCRPBidir based on TruthValue"""
    defaultValue = 2


_CpimExtCRPBidir_Type.__name__ = "TruthValue"
_CpimExtCRPBidir_Object = MibTableColumn
cpimExtCRPBidir = _CpimExtCRPBidir_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 8, 1, 1),
    _CpimExtCRPBidir_Type()
)
cpimExtCRPBidir.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpimExtCRPBidir.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtCRPBidir.setDescription("The Group for which this RP is advertised is a PIM-Bidir group or not.")


class _CpimExtSourceLifetime_Type(Unsigned32):
    """Custom type cpimExtSourceLifetime based on Unsigned32"""
    defaultValue = 210

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CpimExtSourceLifetime_Type.__name__ = "Unsigned32"
_CpimExtSourceLifetime_Object = MibScalar
cpimExtSourceLifetime = _CpimExtSourceLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 9),
    _CpimExtSourceLifetime_Type()
)
cpimExtSourceLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpimExtSourceLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtSourceLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    cpimExtSourceLifetime.setDescription("The maximum time this router will continue to originate State Refresh messages in the absence of traffic from the source itself.")


class _CpimExtStateRefreshInterval_Type(Unsigned32):
    """Custom type cpimExtStateRefreshInterval based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CpimExtStateRefreshInterval_Type.__name__ = "Unsigned32"
_CpimExtStateRefreshInterval_Object = MibScalar
cpimExtStateRefreshInterval = _CpimExtStateRefreshInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 10),
    _CpimExtStateRefreshInterval_Type()
)
cpimExtStateRefreshInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpimExtStateRefreshInterval.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtStateRefreshInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cpimExtStateRefreshInterval.setDescription("The interval between successive State Refresh messages originated by this router.")


class _CpimExtStateRefreshLimitInterval_Type(TimeTicks):
    """Custom type cpimExtStateRefreshLimitInterval based on TimeTicks"""
    defaultValue = 0


_CpimExtStateRefreshLimitInterval_Type.__name__ = "TimeTicks"
_CpimExtStateRefreshLimitInterval_Object = MibScalar
cpimExtStateRefreshLimitInterval = _CpimExtStateRefreshLimitInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 11),
    _CpimExtStateRefreshLimitInterval_Type()
)
cpimExtStateRefreshLimitInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpimExtStateRefreshLimitInterval.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtStateRefreshLimitInterval.setDescription("This router will not forward successive State Refresh messages received at less than this interval.")


class _CpimExtStateRefreshTimeToLive_Type(Unsigned32):
    """Custom type cpimExtStateRefreshTimeToLive based on Unsigned32"""
    defaultValue = 16

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CpimExtStateRefreshTimeToLive_Type.__name__ = "Unsigned32"
_CpimExtStateRefreshTimeToLive_Object = MibScalar
cpimExtStateRefreshTimeToLive = _CpimExtStateRefreshTimeToLive_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 12),
    _CpimExtStateRefreshTimeToLive_Type()
)
cpimExtStateRefreshTimeToLive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpimExtStateRefreshTimeToLive.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtStateRefreshTimeToLive.setDescription("The TTL to be used by this router's originated State Refresh messages if the data packet's TTL is not recorded.")


class _CpimExtInterfaceStateChangeNotifEnabled_Type(TruthValue):
    """Custom type cpimExtInterfaceStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CpimExtInterfaceStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_CpimExtInterfaceStateChangeNotifEnabled_Object = MibScalar
cpimExtInterfaceStateChangeNotifEnabled = _CpimExtInterfaceStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 13),
    _CpimExtInterfaceStateChangeNotifEnabled_Type()
)
cpimExtInterfaceStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpimExtInterfaceStateChangeNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtInterfaceStateChangeNotifEnabled.setDescription("An indication of whether ciscoIetfPimExtInterfaceUp and ciscoIetfPimExtInterfaceDown notifications are enabled.")


class _CpimExtRPMappingChangeNotifEnabled_Type(TruthValue):
    """Custom type cpimExtRPMappingChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CpimExtRPMappingChangeNotifEnabled_Type.__name__ = "TruthValue"
_CpimExtRPMappingChangeNotifEnabled_Object = MibScalar
cpimExtRPMappingChangeNotifEnabled = _CpimExtRPMappingChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 1, 1, 14),
    _CpimExtRPMappingChangeNotifEnabled_Type()
)
cpimExtRPMappingChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpimExtRPMappingChangeNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpimExtRPMappingChangeNotifEnabled.setDescription("An indication of whether the ciscoIetfPimExtRPMappingChange notification is enabled.")
_CiscoIetfPimExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIetfPimExtMIBConformance = _CiscoIetfPimExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2)
)
_CiscoIetfPimExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIetfPimExtMIBCompliances = _CiscoIetfPimExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2, 1)
)
_CiscoIetfPimExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIetfPimExtMIBGroups = _CiscoIetfPimExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2, 2)
)
cPimIfEntry.registerAugmentions(
    ("CISCO-IETF-PIM-EXT-MIB",
     "cpimExtIfEntry")
)
cpimExtIfEntry.setIndexNames(*cPimIfEntry.getIndexNames())
cPimNbrEntry.registerAugmentions(
    ("CISCO-IETF-PIM-EXT-MIB",
     "cpimExtNbrEntry")
)
cpimExtNbrEntry.setIndexNames(*cPimNbrEntry.getIndexNames())
cPimInetMRouteEntry.registerAugmentions(
    ("CISCO-IETF-PIM-EXT-MIB",
     "cpimExtMRouteEntry")
)
cpimExtMRouteEntry.setIndexNames(*cPimInetMRouteEntry.getIndexNames())
cPimInetMRouteNextHopEntry.registerAugmentions(
    ("CISCO-IETF-PIM-EXT-MIB",
     "cpimExtMRouteNextHopEntry")
)
cpimExtMRouteNextHopEntry.setIndexNames(*cPimInetMRouteNextHopEntry.getIndexNames())
cPimCRPEntry.registerAugmentions(
    ("CISCO-IETF-PIM-EXT-MIB",
     "cpimExtCRPEntry")
)
cpimExtCRPEntry.setIndexNames(*cPimCRPEntry.getIndexNames())

# Managed Objects groups

ciscoIetfPimExtGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2, 2, 1)
)
ciscoIetfPimExtGeneralGroup.setObjects(
      *(("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfTrigHelloInterval"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfHelloHoldtime"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfLanPruneDelay"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfPropagationDelay"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfOverrideInterval"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfGenerationID"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfJoinPruneHoldtime"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfGraftRetryInterval"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfMaxGraftRetries"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfSRTTLThreshold"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfLanDelayEnabled"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfSRCapable"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfDRPriority"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfBSRBorder"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtMRouteRPFNeighbor"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtMRouteSourceTimer"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtMRouteOriginatorSRTTL"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetHoldTime"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetExpiryTime"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetPriority"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetRPActive"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtSourceLifetime"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtStateRefreshInterval"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtStateRefreshLimitInterval"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtStateRefreshTimeToLive"))
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfPimExtGeneralGroup.setDescription("A collection of objects to support management of PIM routers")

ciscoIetfPimExtNbrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2, 2, 2)
)
ciscoIetfPimExtNbrGroup.setObjects(
      *(("CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrLANPruneDelay"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrOverrideInterval"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrTBit"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrSRCapable"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrGenId"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrDRPresent"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrDRPriority"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrSecAddress"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrSecMask"))
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtNbrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfPimExtNbrGroup.setDescription("A collection of objects to support management of PIM neighbors")

ciscoIetfPimExtNextHopGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2, 2, 3)
)
ciscoIetfPimExtNextHopGroup.setObjects(
      *(("CISCO-IETF-PIM-EXT-MIB", "cpimExtMRouteNextHopAssertWinner"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtMRouteNextHopAssertTimer"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtMRouteNextHopAssertMetric"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtMRouteNextHopAsrtMtrcPref"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtMRouteNextHopJoinPruneTmr"))
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtNextHopGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfPimExtNextHopGroup.setDescription("A collection of optional objects to provide per-next hop information for diagnostic purposes.")

ciscoIetfPimExtBidirGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2, 2, 4)
)
ciscoIetfPimExtBidirGroup.setObjects(
      *(("CISCO-IETF-PIM-EXT-MIB", "cpimExtBidirDFWinnerAddress"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtBidirDFWinnerUptime"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtBidirDFWnrMtrcPref"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtBidirDFWinnerMetric"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtBidirDFState"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtBidirDFStateTimer"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtIfBidirCapable"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtNbrBidirCapable"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtMRouteBidirGroup"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtCRPBidir"))
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtBidirGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfPimExtBidirGroup.setDescription("A collection of objects to support management of RPs in Bidir mode")

ciscoIetfPimExtNotifEnabledGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2, 2, 6)
)
ciscoIetfPimExtNotifEnabledGroup.setObjects(
      *(("CISCO-IETF-PIM-EXT-MIB", "cpimExtInterfaceStateChangeNotifEnabled"),
        ("CISCO-IETF-PIM-EXT-MIB", "cpimExtRPMappingChangeNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtNotifEnabledGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfPimExtNotifEnabledGroup.setDescription("A collection of objects to indicate whether PIM interface up, PIM interface down, PIM RP mapping change notifications are enabled.")


# Notification objects

ciscoIetfPimExtInterfaceUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 0, 1)
)
ciscoIetfPimExtInterfaceUp.setObjects(
    ("CISCO-IETF-PIM-MIB", "cPimIfStatus")
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtInterfaceUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIetfPimExtInterfaceUp.setDescription("A ciscoIetfPimExtInterfaceUp notification signifies the restoration of a PIM interface. This notification should be generated whenever cPimIfStatus transitions into the 'active' state. cPimIfStatus identifies the interface which was involved in the generation of this notification.")

ciscoIetfPimExtInterfaceDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 0, 2)
)
ciscoIetfPimExtInterfaceDown.setObjects(
    ("CISCO-IETF-PIM-MIB", "cPimIfStatus")
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtInterfaceDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIetfPimExtInterfaceDown.setDescription("A ciscoIetfPimExtInterfaceDown notification signifies the loss of a PIM interface. This notification should be generated whenever an entry is about to be deleted from the cPimIfTable. cPimIfStatus identifies the interface which was involved in the generation of this notification.")

ciscoIetfPimExtRPMappingChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 0, 3)
)
ciscoIetfPimExtRPMappingChange.setObjects(
      *(("CISCO-IETF-PIM-EXT-MIB", "cpimExtRPSetHoldTime"),
        ("CISCO-PIM-MIB", "cpimRPMappingChangeType"))
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtRPMappingChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIetfPimExtRPMappingChange.setDescription("A ciscoIetfPimExtRPMappingChange notification signifies a change in the RP Mapping on the device in question. A change in RP Mapping could be because of addition of new entries to the RP Mapping cache, deletion of existing entries, or a modification to an existing mapping. The type of change is indicated by cpimRPMappingChangeType. cpimExtRPSetHoldTime is used to identify the row in the cpimExtRPSetTable that is responsible for the generation of this notification. In case of modification to existing entries, a notification should be generated once before the modification (with cpimRPMappingChangeType set to 'modifiedOldMapping') and once after modification (with cpimRPMappingChangeType set to 'modifiedNewMapping'). NOTE: A high frequency of RP Mapping change could result in a large number of ciscoIetfPimExtRPMappingChange notifications being generated. Hence, in environments where the possibility of a high frequency of RP Mapping change exists, enable this notification with utmost care.")


# Notifications groups

ciscoIetfPimExtNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2, 2, 5)
)
ciscoIetfPimExtNotificationGroup.setObjects(
      *(("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtInterfaceUp"),
        ("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtInterfaceDown"),
        ("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtRPMappingChange"))
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIetfPimExtNotificationGroup.setDescription("A collection of notification objects to support PIM interface up, PIM interface down, PIM RP mapping change events.")


# Agent capabilities


# Module compliance

ciscoIetfPimExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2, 1, 1)
)
ciscoIetfPimExtMIBCompliance.setObjects(
      *(("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtGeneralGroup"),
        ("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtNbrGroup"),
        ("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtNextHopGroup"),
        ("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtBidirGroup"))
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIetfPimExtMIBCompliance.setDescription("The compliance statement for routers running PIM and implementing the PIM MIB.")

ciscoIetfPimExtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 120, 2, 1, 2)
)
ciscoIetfPimExtMIBComplianceRev1.setObjects(
      *(("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtGeneralGroup"),
        ("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtNbrGroup"),
        ("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtNextHopGroup"),
        ("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtBidirGroup"),
        ("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtNotificationGroup"),
        ("CISCO-IETF-PIM-EXT-MIB", "ciscoIetfPimExtNotifEnabledGroup"))
)
if mibBuilder.loadTexts:
    ciscoIetfPimExtMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIetfPimExtMIBComplianceRev1.setDescription("The compliance statement for routers running PIM and implementing the PIM MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-PIM-EXT-MIB",
    **{"ciscoIetfPimExtMIB": ciscoIetfPimExtMIB,
       "ciscoIetfPimExtNotifs": ciscoIetfPimExtNotifs,
       "ciscoIetfPimExtInterfaceUp": ciscoIetfPimExtInterfaceUp,
       "ciscoIetfPimExtInterfaceDown": ciscoIetfPimExtInterfaceDown,
       "ciscoIetfPimExtRPMappingChange": ciscoIetfPimExtRPMappingChange,
       "ciscoIetfPimExtMIBObjects": ciscoIetfPimExtMIBObjects,
       "ciscoPimExt": ciscoPimExt,
       "cpimExtIfTable": cpimExtIfTable,
       "cpimExtIfEntry": cpimExtIfEntry,
       "cpimExtIfTrigHelloInterval": cpimExtIfTrigHelloInterval,
       "cpimExtIfHelloHoldtime": cpimExtIfHelloHoldtime,
       "cpimExtIfLanPruneDelay": cpimExtIfLanPruneDelay,
       "cpimExtIfPropagationDelay": cpimExtIfPropagationDelay,
       "cpimExtIfOverrideInterval": cpimExtIfOverrideInterval,
       "cpimExtIfGenerationID": cpimExtIfGenerationID,
       "cpimExtIfJoinPruneHoldtime": cpimExtIfJoinPruneHoldtime,
       "cpimExtIfGraftRetryInterval": cpimExtIfGraftRetryInterval,
       "cpimExtIfMaxGraftRetries": cpimExtIfMaxGraftRetries,
       "cpimExtIfSRTTLThreshold": cpimExtIfSRTTLThreshold,
       "cpimExtIfLanDelayEnabled": cpimExtIfLanDelayEnabled,
       "cpimExtIfSRCapable": cpimExtIfSRCapable,
       "cpimExtIfDRPriority": cpimExtIfDRPriority,
       "cpimExtIfBidirCapable": cpimExtIfBidirCapable,
       "cpimExtIfBSRBorder": cpimExtIfBSRBorder,
       "cpimExtNbrTable": cpimExtNbrTable,
       "cpimExtNbrEntry": cpimExtNbrEntry,
       "cpimExtNbrLANPruneDelay": cpimExtNbrLANPruneDelay,
       "cpimExtNbrOverrideInterval": cpimExtNbrOverrideInterval,
       "cpimExtNbrTBit": cpimExtNbrTBit,
       "cpimExtNbrSRCapable": cpimExtNbrSRCapable,
       "cpimExtNbrGenId": cpimExtNbrGenId,
       "cpimExtNbrBidirCapable": cpimExtNbrBidirCapable,
       "cpimExtNbrDRPresent": cpimExtNbrDRPresent,
       "cpimExtNbrDRPriority": cpimExtNbrDRPriority,
       "cpimExtNbrSecAddressTable": cpimExtNbrSecAddressTable,
       "cpimExtNbrSecAddressEntry": cpimExtNbrSecAddressEntry,
       "cpimExtNbrSecAddress": cpimExtNbrSecAddress,
       "cpimExtNbrSecMask": cpimExtNbrSecMask,
       "cpimExtMRouteTable": cpimExtMRouteTable,
       "cpimExtMRouteEntry": cpimExtMRouteEntry,
       "cpimExtMRouteRPFNeighbor": cpimExtMRouteRPFNeighbor,
       "cpimExtMRouteSourceTimer": cpimExtMRouteSourceTimer,
       "cpimExtMRouteOriginatorSRTTL": cpimExtMRouteOriginatorSRTTL,
       "cpimExtMRouteBidirGroup": cpimExtMRouteBidirGroup,
       "cpimExtMRouteNextHopTable": cpimExtMRouteNextHopTable,
       "cpimExtMRouteNextHopEntry": cpimExtMRouteNextHopEntry,
       "cpimExtMRouteNextHopAssertWinner": cpimExtMRouteNextHopAssertWinner,
       "cpimExtMRouteNextHopAssertTimer": cpimExtMRouteNextHopAssertTimer,
       "cpimExtMRouteNextHopAssertMetric": cpimExtMRouteNextHopAssertMetric,
       "cpimExtMRouteNextHopAsrtMtrcPref": cpimExtMRouteNextHopAsrtMtrcPref,
       "cpimExtMRouteNextHopJoinPruneTmr": cpimExtMRouteNextHopJoinPruneTmr,
       "cpimExtBidirDFTable": cpimExtBidirDFTable,
       "cpimExtBidirDFEntry": cpimExtBidirDFEntry,
       "cpimExtBidirDFIfIndex": cpimExtBidirDFIfIndex,
       "cpimExtBidirDFRPAddressType": cpimExtBidirDFRPAddressType,
       "cpimExtBidirDFRPAddress": cpimExtBidirDFRPAddress,
       "cpimExtBidirDFWinnerAddress": cpimExtBidirDFWinnerAddress,
       "cpimExtBidirDFWinnerUptime": cpimExtBidirDFWinnerUptime,
       "cpimExtBidirDFWnrMtrcPref": cpimExtBidirDFWnrMtrcPref,
       "cpimExtBidirDFWinnerMetric": cpimExtBidirDFWinnerMetric,
       "cpimExtBidirDFState": cpimExtBidirDFState,
       "cpimExtBidirDFStateTimer": cpimExtBidirDFStateTimer,
       "cpimExtRPSetTable": cpimExtRPSetTable,
       "cpimExtRPSetEntry": cpimExtRPSetEntry,
       "cpimExtRPSetComponent": cpimExtRPSetComponent,
       "cpimExtRPSetAddrType": cpimExtRPSetAddrType,
       "cpimExtRPSetGroupAddress": cpimExtRPSetGroupAddress,
       "cpimExtRPSetGroupMask": cpimExtRPSetGroupMask,
       "cpimExtRPSetType": cpimExtRPSetType,
       "cpimExtRPSetProtocol": cpimExtRPSetProtocol,
       "cpimExtRPSetAddress": cpimExtRPSetAddress,
       "cpimExtRPSetHoldTime": cpimExtRPSetHoldTime,
       "cpimExtRPSetExpiryTime": cpimExtRPSetExpiryTime,
       "cpimExtRPSetPriority": cpimExtRPSetPriority,
       "cpimExtRPSetRPActive": cpimExtRPSetRPActive,
       "cpimExtCRPTable": cpimExtCRPTable,
       "cpimExtCRPEntry": cpimExtCRPEntry,
       "cpimExtCRPBidir": cpimExtCRPBidir,
       "cpimExtSourceLifetime": cpimExtSourceLifetime,
       "cpimExtStateRefreshInterval": cpimExtStateRefreshInterval,
       "cpimExtStateRefreshLimitInterval": cpimExtStateRefreshLimitInterval,
       "cpimExtStateRefreshTimeToLive": cpimExtStateRefreshTimeToLive,
       "cpimExtInterfaceStateChangeNotifEnabled": cpimExtInterfaceStateChangeNotifEnabled,
       "cpimExtRPMappingChangeNotifEnabled": cpimExtRPMappingChangeNotifEnabled,
       "ciscoIetfPimExtMIBConformance": ciscoIetfPimExtMIBConformance,
       "ciscoIetfPimExtMIBCompliances": ciscoIetfPimExtMIBCompliances,
       "ciscoIetfPimExtMIBCompliance": ciscoIetfPimExtMIBCompliance,
       "ciscoIetfPimExtMIBComplianceRev1": ciscoIetfPimExtMIBComplianceRev1,
       "ciscoIetfPimExtMIBGroups": ciscoIetfPimExtMIBGroups,
       "ciscoIetfPimExtGeneralGroup": ciscoIetfPimExtGeneralGroup,
       "ciscoIetfPimExtNbrGroup": ciscoIetfPimExtNbrGroup,
       "ciscoIetfPimExtNextHopGroup": ciscoIetfPimExtNextHopGroup,
       "ciscoIetfPimExtBidirGroup": ciscoIetfPimExtBidirGroup,
       "ciscoIetfPimExtNotificationGroup": ciscoIetfPimExtNotificationGroup,
       "ciscoIetfPimExtNotifEnabledGroup": ciscoIetfPimExtNotifEnabledGroup}
)
