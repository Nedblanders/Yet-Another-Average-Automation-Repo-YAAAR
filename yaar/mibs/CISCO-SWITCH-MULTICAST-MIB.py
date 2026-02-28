# SNMP MIB module (CISCO-SWITCH-MULTICAST-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SWITCH-MULTICAST-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:07:14 2026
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

(CiscoInterfaceIndexList,
 EntPhysicalIndexOrZero) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoInterfaceIndexList",
    "EntPhysicalIndexOrZero")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(InterfaceIndex,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType")

(MplsVpnId,) = mibBuilder.importSymbols(
    "MPLS-VPN-MIB",
    "MplsVpnId")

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
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoSwitchMulticastMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504)
)
if mibBuilder.loadTexts:
    ciscoSwitchMulticastMIB.setRevisions(
        ("2010-05-27 00:01",
         "2008-03-20 00:00",
         "2006-01-06 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSwitchMulticastMIB.setLastUpdated("201005270001Z")
if mibBuilder.loadTexts:
    ciscoSwitchMulticastMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSwitchMulticastMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSwitchMulticastMIB.setDescription("This MIB module defines management objects for the Multicast Switching features on Cisco Layer 2/3 devices. Definition of some of the terms used in this MIB: Multicast Replication - The mechanism by which a system creates one or more copies of a multicast packet for forwarding. Ingress Multicast Replication - A type of multicast replication where the replication engine on the ingress module always performs the whole replication. Egress Multicast Replication - A type of multicast replication where the replication engines on both the ingress and egress modules perform the replication. VPN - Virtual private network. A secure IP-based network that shares resources with one or more physical networks. VRF - VPN Routing and Forwarding instance Consists of an IP routing table, a derived forwarding table, a set of interfaces that use the forwarding table, and a set of rules and routing protocols that determine what goes into the forwarding table. MVPN - Multicast VPN MVRF - Multicast VRF A VRF which has multicast routing enabled. VRF-lite - A feature that enables a service provider to support two or more VPNs, where IP addresses can be overlapped among the VPNs. LTL - Local Target Logic A hardware resource table to aid in switching. OIF - Outgoing Interface The interface through which packets are forwarded out. DF - Designated Forwarder.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CswmMIBNotifs_ObjectIdentity = ObjectIdentity
cswmMIBNotifs = _CswmMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 0)
)
_CswmMIBObjects_ObjectIdentity = ObjectIdentity
cswmMIBObjects = _CswmMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1)
)
_CswmGlobal_ObjectIdentity = ObjectIdentity
cswmGlobal = _CswmGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 1)
)


class _CswmMvpnHwSwitchingStatus_Type(Integer32):
    """Custom type cswmMvpnHwSwitchingStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notCapable", 1),
          ("enable", 2),
          ("disable", 3))
    )


_CswmMvpnHwSwitchingStatus_Type.__name__ = "Integer32"
_CswmMvpnHwSwitchingStatus_Object = MibScalar
cswmMvpnHwSwitchingStatus = _CswmMvpnHwSwitchingStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 1, 1),
    _CswmMvpnHwSwitchingStatus_Type()
)
cswmMvpnHwSwitchingStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmMvpnHwSwitchingStatus.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvpnHwSwitchingStatus.setDescription("Indicates the MVPN hardware switching status. 'notCapable' - This device is not capable of MVPN hardware switching 'enable' - MVPN hardware switching is enabled. 'disable' - MVPN hardware switching is disabled.")


class _CswmVrfLiteStatus_Type(Integer32):
    """Custom type cswmVrfLiteStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notCapable", 1),
          ("enable", 2),
          ("disable", 3))
    )


_CswmVrfLiteStatus_Type.__name__ = "Integer32"
_CswmVrfLiteStatus_Object = MibScalar
cswmVrfLiteStatus = _CswmVrfLiteStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 1, 2),
    _CswmVrfLiteStatus_Type()
)
cswmVrfLiteStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmVrfLiteStatus.setStatus("current")
if mibBuilder.loadTexts:
    cswmVrfLiteStatus.setDescription("Indicates the VRF-Lite switching status. 'notCapable' - This device is not capable of VRF-Lite switching. 'enable' - VRF-Lite switching is enabled. 'disable' - VRF-Lite switching is disabled.")


class _CswmMRouteConsistCheck_Type(Integer32):
    """Custom type cswmMRouteConsistCheck based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notCapable", 1),
          ("enable", 2),
          ("disable", 3))
    )


_CswmMRouteConsistCheck_Type.__name__ = "Integer32"
_CswmMRouteConsistCheck_Object = MibScalar
cswmMRouteConsistCheck = _CswmMRouteConsistCheck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 1, 3),
    _CswmMRouteConsistCheck_Type()
)
cswmMRouteConsistCheck.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswmMRouteConsistCheck.setStatus("current")
if mibBuilder.loadTexts:
    cswmMRouteConsistCheck.setDescription("Specifies the Multicast Routing(mroute) Table consistency checker support mode. The consistency checker scans the mroute table and assures that multicast-hardware entries are consistent with mroute table. 'notCapable' - This device is not capable of mroute consistency checker 'enable' - mroute consistency checker is enabled. 'disable' - mroute consistency checker is disabled. When the value of this object is 'notCapable' the object value is not writable. The value 'notCapable' can not be set.")


class _CswmProcessorConsistCheck_Type(Integer32):
    """Custom type cswmProcessorConsistCheck based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notCapable", 1),
          ("enable", 2),
          ("disable", 3))
    )


_CswmProcessorConsistCheck_Type.__name__ = "Integer32"
_CswmProcessorConsistCheck_Object = MibScalar
cswmProcessorConsistCheck = _CswmProcessorConsistCheck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 1, 4),
    _CswmProcessorConsistCheck_Type()
)
cswmProcessorConsistCheck.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswmProcessorConsistCheck.setStatus("current")
if mibBuilder.loadTexts:
    cswmProcessorConsistCheck.setDescription("Specifies the Processor consistency checker support mode. In a multiple processor device, the consistency checker assures that multicast flow entries are consistent across processors. Example: In a Catalyst 6000 series device, which has a Route Processor (RP) and a Switch Processor (SP), the consistency checker assures that multicast flow entries on the Route Processor and the Switch Processor are consistent. 'notCapable' - This device is not capable of processor consistency checker 'enable' - processor consistency checker is enabled. 'disable' - processor consistency checker is disabled. When the value of this object is 'notCapable' the object value is not writable. The value 'notCapable' can not be set.")
_CswmReplication_ObjectIdentity = ObjectIdentity
cswmReplication = _CswmReplication_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 2)
)
_CswmReplCapabilityTable_Object = MibTable
cswmReplCapabilityTable = _CswmReplCapabilityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cswmReplCapabilityTable.setStatus("current")
if mibBuilder.loadTexts:
    cswmReplCapabilityTable.setDescription("A table containing multicast replication capability information.")
_CswmReplCapabilityEntry_Object = MibTableRow
cswmReplCapabilityEntry = _CswmReplCapabilityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 2, 1, 1)
)
cswmReplCapabilityEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmReplConfigAddrType"),
)
if mibBuilder.loadTexts:
    cswmReplCapabilityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswmReplCapabilityEntry.setDescription("A conceptual row of cswmReplCapabilityTable, containing the multicast replication capability information for per module (identified by entPhysicalIndex) per Internet address type supported on the managed system. An entry is created by the agent at the system power-up or module insertion.")


class _CswmReplCapability_Type(Bits):
    """Custom type cswmReplCapability based on Bits"""
    namedValues = NamedValues(
        *(("ingress", 0),
          ("egress", 1))
    )

_CswmReplCapability_Type.__name__ = "Bits"
_CswmReplCapability_Object = MibTableColumn
cswmReplCapability = _CswmReplCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 2, 1, 1, 1),
    _CswmReplCapability_Type()
)
cswmReplCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmReplCapability.setStatus("current")
if mibBuilder.loadTexts:
    cswmReplCapability.setDescription("Indicates the multicast replication capability. The replication capability of a module for a particular address type is dependent on the hardware and software capabilities of the module.")
_CswmReplConfigTable_Object = MibTable
cswmReplConfigTable = _CswmReplConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cswmReplConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cswmReplConfigTable.setDescription("A table containing multicast flow replication information for the device.")
_CswmReplConfigEntry_Object = MibTableRow
cswmReplConfigEntry = _CswmReplConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 2, 2, 1)
)
cswmReplConfigEntry.setIndexNames(
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmReplConfigAddrType"),
)
if mibBuilder.loadTexts:
    cswmReplConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswmReplConfigEntry.setDescription("A conceptual row of cswmReplConfigTable, containing multicast flow replication information.")
_CswmReplConfigAddrType_Type = InetAddressType
_CswmReplConfigAddrType_Object = MibTableColumn
cswmReplConfigAddrType = _CswmReplConfigAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 2, 2, 1, 1),
    _CswmReplConfigAddrType_Type()
)
cswmReplConfigAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswmReplConfigAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cswmReplConfigAddrType.setDescription("The Internet address type supporting multicast flow replication.")


class _CswmReplConfigCurMode_Type(Integer32):
    """Custom type cswmReplConfigCurMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notCapable", 1),
          ("ingress", 2),
          ("egressAndIngress", 3))
    )


_CswmReplConfigCurMode_Type.__name__ = "Integer32"
_CswmReplConfigCurMode_Object = MibTableColumn
cswmReplConfigCurMode = _CswmReplConfigCurMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 2, 2, 1, 2),
    _CswmReplConfigCurMode_Type()
)
cswmReplConfigCurMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswmReplConfigCurMode.setStatus("current")
if mibBuilder.loadTexts:
    cswmReplConfigCurMode.setDescription("Specifies the current mode of multicast flow replication for this address type. 'notCapable' - This device is not capable of Multicast flow replication for this address type. 'ingress' - The current mode of replication is ingress. 'egressAndIngress' - The current mode of replication is egress and ingress. When the value of this object is 'notCapable' the object value is not writable. The value 'notCapable' can not be set. The values of cswmReplCapability for the modules on the system should be considered when setting the value for this object. Certain systems may not be fully operational in a particular replication mode if there is an inconsistency between this object and the values of cswmReplCapability.")


class _CswmReplConfigAutoDetect_Type(Integer32):
    """Custom type cswmReplConfigAutoDetect based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notCapable", 1),
          ("enable", 2),
          ("disable", 3))
    )


_CswmReplConfigAutoDetect_Type.__name__ = "Integer32"
_CswmReplConfigAutoDetect_Object = MibTableColumn
cswmReplConfigAutoDetect = _CswmReplConfigAutoDetect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 2, 2, 1, 3),
    _CswmReplConfigAutoDetect_Type()
)
cswmReplConfigAutoDetect.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswmReplConfigAutoDetect.setStatus("current")
if mibBuilder.loadTexts:
    cswmReplConfigAutoDetect.setDescription("Specifies the auto-detection of multicast replication mode for this address type. 'notCapable' - This device is not capable of Auto-detection of multicast replication mode for this address type. 'enable' - The auto-detection of multicast replication mode is enabled. 'disable' - The auto-detection of multicast replication mode is disabled. When the value of this object is 'notCapable' the object value is not writable. The value 'notCapable' can not be set.")


class _CswmGlobalReplcationMode_Type(Integer32):
    """Custom type cswmGlobalReplcationMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notCapable", 1),
          ("ingress", 2),
          ("egress", 3))
    )


_CswmGlobalReplcationMode_Type.__name__ = "Integer32"
_CswmGlobalReplcationMode_Object = MibScalar
cswmGlobalReplcationMode = _CswmGlobalReplcationMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 2, 3),
    _CswmGlobalReplcationMode_Type()
)
cswmGlobalReplcationMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswmGlobalReplcationMode.setStatus("current")
if mibBuilder.loadTexts:
    cswmGlobalReplcationMode.setDescription("Specifies the current mode of multicast flow replication for all Internet address types supporting multicast flow replication. 'notCapable' - This device is not capable of Multicast flow replication. 'ingress' - The current mode of replication is ingress. 'egress' - The current mode of replication is egress. When the value of this object is 'notCapable' the object value is not writable. The value 'notCapable' can not be set. The values of cswmReplCapability for the modules on the system should be considered when setting the value for this object. Certain systems may not be fully operational in a particular replication mode if there is an inconsistency between this object and the values of cswmReplCapability.")
_CswmMvrfStats_ObjectIdentity = ObjectIdentity
cswmMvrfStats = _CswmMvrfStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 3)
)
_CswmMvrfStatsTable_Object = MibTable
cswmMvrfStatsTable = _CswmMvrfStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cswmMvrfStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfStatsTable.setDescription("A table containing multicast flow statistics information on each Multicast VPN routing/forwarding instance (MVRF).")
_CswmMvrfStatsEntry_Object = MibTableRow
cswmMvrfStatsEntry = _CswmMvrfStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 3, 1, 1)
)
cswmMvrfStatsEntry.setIndexNames(
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfName"),
)
if mibBuilder.loadTexts:
    cswmMvrfStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfStatsEntry.setDescription("A conceptual row of cswmMvrfStatsTable, containing multicast flow statistics for each MVRF.")
_CswmMvrfName_Type = MplsVpnId
_CswmMvrfName_Object = MibTableColumn
cswmMvrfName = _CswmMvrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 3, 1, 1, 1),
    _CswmMvrfName_Type()
)
cswmMvrfName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswmMvrfName.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfName.setDescription("The human-readable name of this VPN.")
_CswmMvrfTotalFlows_Type = Gauge32
_CswmMvrfTotalFlows_Object = MibTableColumn
cswmMvrfTotalFlows = _CswmMvrfTotalFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 3, 1, 1, 2),
    _CswmMvrfTotalFlows_Type()
)
cswmMvrfTotalFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmMvrfTotalFlows.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfTotalFlows.setDescription("Indicates the total number of multicast flow entries installed for this MVRF.")
_CswmMvrfPartialFlows_Type = Gauge32
_CswmMvrfPartialFlows_Object = MibTableColumn
cswmMvrfPartialFlows = _CswmMvrfPartialFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 3, 1, 1, 3),
    _CswmMvrfPartialFlows_Type()
)
cswmMvrfPartialFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmMvrfPartialFlows.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfPartialFlows.setDescription("Indicates the total number of multicast partial short cut flow entries installed for this MVRF.")
_CswmMvrfRpfMfdFlows_Type = Gauge32
_CswmMvrfRpfMfdFlows_Object = MibTableColumn
cswmMvrfRpfMfdFlows = _CswmMvrfRpfMfdFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 3, 1, 1, 4),
    _CswmMvrfRpfMfdFlows_Type()
)
cswmMvrfRpfMfdFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmMvrfRpfMfdFlows.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfRpfMfdFlows.setDescription("Indicates the total number of Reverse Path Forwarding(RPF) Multicast Fast Drop(MFD) flow entries installed for this MVRF.")
_CswmBiDirPimDfStats_ObjectIdentity = ObjectIdentity
cswmBiDirPimDfStats = _CswmBiDirPimDfStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 4)
)
_CswmBiDirPimDfUsed_Type = Unsigned32
_CswmBiDirPimDfUsed_Object = MibScalar
cswmBiDirPimDfUsed = _CswmBiDirPimDfUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 4, 1),
    _CswmBiDirPimDfUsed_Type()
)
cswmBiDirPimDfUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmBiDirPimDfUsed.setStatus("current")
if mibBuilder.loadTexts:
    cswmBiDirPimDfUsed.setUnits("entries")
if mibBuilder.loadTexts:
    cswmBiDirPimDfUsed.setDescription("The number of Bi-directional PIM Designated Forwarder entries currently in use by the default MVRF on the device.")
_CswmBiDirPimDfTotal_Type = Unsigned32
_CswmBiDirPimDfTotal_Object = MibScalar
cswmBiDirPimDfTotal = _CswmBiDirPimDfTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 4, 2),
    _CswmBiDirPimDfTotal_Type()
)
cswmBiDirPimDfTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmBiDirPimDfTotal.setStatus("current")
if mibBuilder.loadTexts:
    cswmBiDirPimDfTotal.setUnits("entries")
if mibBuilder.loadTexts:
    cswmBiDirPimDfTotal.setDescription("The total number of Bi-directional PIM Designated Forwarder entries for the default MVRF on the device.")
_CswmMvrfBiDirPimDfUsageTable_Object = MibTable
cswmMvrfBiDirPimDfUsageTable = _CswmMvrfBiDirPimDfUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfUsageTable.setDescription("A table containing multicast Bi-directional PIM Designated Forwarder usage information on each Multicast VPN routing/forwarding instance (MVRF) for every Internet address type supported.")
_CswmMvrfBiDirPimDfUsageEntry_Object = MibTableRow
cswmMvrfBiDirPimDfUsageEntry = _CswmMvrfBiDirPimDfUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 4, 3, 1)
)
cswmMvrfBiDirPimDfUsageEntry.setIndexNames(
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfName"),
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfBiDirPimDfAddrType"),
)
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfUsageEntry.setDescription("A conceptual row of cswmMvrfBiDirPimDfUsageTable, containing multicast Bi-directional PIM Designated Forwarder usage information on each MVRF per Internet address type.")
_CswmMvrfBiDirPimDfAddrType_Type = InetAddressType
_CswmMvrfBiDirPimDfAddrType_Object = MibTableColumn
cswmMvrfBiDirPimDfAddrType = _CswmMvrfBiDirPimDfAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 4, 3, 1, 1),
    _CswmMvrfBiDirPimDfAddrType_Type()
)
cswmMvrfBiDirPimDfAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfAddrType.setDescription("This object indicates the internet address type for which the multicast Bi-directional PIM Designated Forwarder usage information is collected.")
_CswmMvrfBiDirPimDfUsed_Type = Unsigned32
_CswmMvrfBiDirPimDfUsed_Object = MibTableColumn
cswmMvrfBiDirPimDfUsed = _CswmMvrfBiDirPimDfUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 4, 3, 1, 2),
    _CswmMvrfBiDirPimDfUsed_Type()
)
cswmMvrfBiDirPimDfUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfUsed.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfUsed.setUnits("entries")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfUsed.setDescription("The number of Bi-directional PIM Designated Forwarder entries currently in use.")
_CswmMvrfBiDirPimDfTotal_Type = Unsigned32
_CswmMvrfBiDirPimDfTotal_Object = MibTableColumn
cswmMvrfBiDirPimDfTotal = _CswmMvrfBiDirPimDfTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 4, 3, 1, 3),
    _CswmMvrfBiDirPimDfTotal_Type()
)
cswmMvrfBiDirPimDfTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfTotal.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfTotal.setUnits("entries")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfTotal.setDescription("The total number of Bi-directional PIM Designated Forwarder entries.")
_CswmLtlStats_ObjectIdentity = ObjectIdentity
cswmLtlStats = _CswmLtlStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 5)
)
_CswmLtlUsed_Type = Unsigned32
_CswmLtlUsed_Object = MibScalar
cswmLtlUsed = _CswmLtlUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 5, 1),
    _CswmLtlUsed_Type()
)
cswmLtlUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmLtlUsed.setStatus("current")
if mibBuilder.loadTexts:
    cswmLtlUsed.setDescription("This object indicates the number of Multicast LTL entries currently used by this device.")
_CswmLtlTotal_Type = Unsigned32
_CswmLtlTotal_Object = MibScalar
cswmLtlTotal = _CswmLtlTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 5, 2),
    _CswmLtlTotal_Type()
)
cswmLtlTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmLtlTotal.setStatus("current")
if mibBuilder.loadTexts:
    cswmLtlTotal.setDescription("This object indicates the total number of Multicast LTL entries available for this device.")
_CswmForwarding_ObjectIdentity = ObjectIdentity
cswmForwarding = _CswmForwarding_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 6)
)
_CswmForwardingTable_Object = MibTable
cswmForwardingTable = _CswmForwardingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cswmForwardingTable.setStatus("current")
if mibBuilder.loadTexts:
    cswmForwardingTable.setDescription("A table containing multicast forwarding information.")
_CswmForwardingEntry_Object = MibTableRow
cswmForwardingEntry = _CswmForwardingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 6, 1, 1)
)
cswmForwardingEntry.setIndexNames(
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmInterfaceIndex"),
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmForwardingAddrType"),
)
if mibBuilder.loadTexts:
    cswmForwardingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswmForwardingEntry.setDescription("A conceptual row of cswmForwardingTable, containing multicast forwarding information on a particular interface for every Internet address type supported.")
_CswmInterfaceIndex_Type = InterfaceIndex
_CswmInterfaceIndex_Object = MibTableColumn
cswmInterfaceIndex = _CswmInterfaceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 6, 1, 1, 1),
    _CswmInterfaceIndex_Type()
)
cswmInterfaceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswmInterfaceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cswmInterfaceIndex.setDescription("This object specifies the ifIndex for interface capable of performing forwarding.")
_CswmForwardingAddrType_Type = InetAddressType
_CswmForwardingAddrType_Object = MibTableColumn
cswmForwardingAddrType = _CswmForwardingAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 6, 1, 1, 2),
    _CswmForwardingAddrType_Type()
)
cswmForwardingAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswmForwardingAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cswmForwardingAddrType.setDescription("This object specifies the internet address type of the multicast forwarding.")


class _CswmForwardingEnabled_Type(Integer32):
    """Custom type cswmForwardingEnabled based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notCapable", 1),
          ("enable", 2),
          ("disable", 3))
    )


_CswmForwardingEnabled_Type.__name__ = "Integer32"
_CswmForwardingEnabled_Object = MibTableColumn
cswmForwardingEnabled = _CswmForwardingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 6, 1, 1, 3),
    _CswmForwardingEnabled_Type()
)
cswmForwardingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswmForwardingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cswmForwardingEnabled.setDescription("This object specifies whether multicast forwarding is supported on this interface for a particular internet address type. 'notCapable' - A read-only value which indicates that this interface is not capable of multicast forwarding for this internet address type. This value cannot be used in SET operation. 'enable' - multicast forwarding is enabled. 'disable' - multicast forwarding is disabled. This object is not writable if the value of this object is 'notCapable'.")
_CswmFlowQueryResult_ObjectIdentity = ObjectIdentity
cswmFlowQueryResult = _CswmFlowQueryResult_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7)
)
_CswmFlowMaxQueries_Type = Unsigned32
_CswmFlowMaxQueries_Object = MibScalar
cswmFlowMaxQueries = _CswmFlowMaxQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 1),
    _CswmFlowMaxQueries_Type()
)
cswmFlowMaxQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowMaxQueries.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowMaxQueries.setDescription("Maximum number of query entries allowed to be outstanding at any time, in the cswmFlowQueryTable. The typical value for this object is 5.")
_CswmFlowQueryTable_Object = MibTable
cswmFlowQueryTable = _CswmFlowQueryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cswmFlowQueryTable.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryTable.setDescription("A control table used to query the switching engine by specifying retrieval criteria for IP multicast L3 flows. Each row instance in the table represents a query with its parameters. The resulting per-flow data if requested for each instance of a query in this table is returned in the cswmFlowResultTable. A row in this table can be created by setting the corresponding instance of cswmFlowQueryStatus to 'createAndGo'. A row can be deleted by setting the corresponding instance of cswmFlowQueryStatus to 'destroy'. The maximum number of entries (rows) in this table cannot exceed the value of cswmFlowMaxQueries object.")
_CswmFlowQueryEntry_Object = MibTableRow
cswmFlowQueryEntry = _CswmFlowQueryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1)
)
cswmFlowQueryEntry.setIndexNames(
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryIndex"),
)
if mibBuilder.loadTexts:
    cswmFlowQueryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryEntry.setDescription("A conceptual row of the cswmFlowQueryTable used to setup retrieval criteria to search for IP multicast L3 flows on a switching engine entity in the device.")
_CswmFlowQueryIndex_Type = Unsigned32
_CswmFlowQueryIndex_Object = MibTableColumn
cswmFlowQueryIndex = _CswmFlowQueryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 1),
    _CswmFlowQueryIndex_Type()
)
cswmFlowQueryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswmFlowQueryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryIndex.setDescription("An arbitrary integer in the range of 1 to cswmFlowMaxQueries to identify this control query.")


class _CswmFlowQueryMask_Type(Bits):
    """Custom type cswmFlowQueryMask based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("vrf", 0),
          ("group", 1),
          ("groupmask", 2),
          ("source", 3))
    )

_CswmFlowQueryMask_Type.__name__ = "Bits"
_CswmFlowQueryMask_Object = MibTableColumn
cswmFlowQueryMask = _CswmFlowQueryMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 2),
    _CswmFlowQueryMask_Type()
)
cswmFlowQueryMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQueryMask.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryMask.setDescription("This object is used to set up the query criteria for the multicast flows of interest. If any one of the defined BITs is set, then the objects(s) corresponding to the BITS in the same row instance will be used for the search. Specifically, if the 'vrf' BIT is set, then the cswmFlowQueryMvrf object will be included in the search criteria. The 'vrf' BIT can be set in combination with any other BIT for the search. If the 'group' BIT is set, then the cswmFlowQueryGroup object will be used as the search criteria. If the 'groupmask' BIT is set, then the cswmFlowQueryGroup and cswmFlowQueryGroupMask objects will be used as the search criteria. If the 'source' BIT is set, then the cswmFlowQuerySource and cswmFlowQueryGroup objects will be used as the search criteria. It is SNMP managers' responsibility to turn on certain bits on in this object instance, if necessary, and the corresponding flow parameter variables to the appropriate values in order to setup the desired query criteria.")
_CswmFlowQueryMvrf_Type = MplsVpnId
_CswmFlowQueryMvrf_Object = MibTableColumn
cswmFlowQueryMvrf = _CswmFlowQueryMvrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 3),
    _CswmFlowQueryMvrf_Type()
)
cswmFlowQueryMvrf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQueryMvrf.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryMvrf.setDescription("The human-readable name of the Multicast Virtual Private Network (MVPN) routing/forwarding instance (MVRF). When the 'mvrf' bit of cswmFlowQueryMask object in the same row is on, an appropriate value should be specified and only flows with the specified MVRF name will be contained in the result table. If the 'mvrf' bit in the associated cswmFlowQueryMask is cleared, this object is ignored during the query, and all the flows corresponding to the default MVRF will be considered.")


class _CswmFlowQueryAddrType_Type(InetAddressType):
    """Custom type cswmFlowQueryAddrType based on InetAddressType"""
    defaultValue = 1


_CswmFlowQueryAddrType_Type.__name__ = "InetAddressType"
_CswmFlowQueryAddrType_Object = MibTableColumn
cswmFlowQueryAddrType = _CswmFlowQueryAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 4),
    _CswmFlowQueryAddrType_Type()
)
cswmFlowQueryAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQueryAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryAddrType.setDescription("The Internet address type for this multicast search query.")


class _CswmFlowQuerySource_Type(InetAddress):
    """Custom type cswmFlowQuerySource based on InetAddress"""
    defaultHexValue = "00000000"


_CswmFlowQuerySource_Type.__name__ = "InetAddress"
_CswmFlowQuerySource_Object = MibTableColumn
cswmFlowQuerySource = _CswmFlowQuerySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 5),
    _CswmFlowQuerySource_Type()
)
cswmFlowQuerySource.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQuerySource.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQuerySource.setDescription("The source Internet address of the IP multicast layer 3 flows. When the 'source' BIT of cswmFlowQueryMask object in the same row is on, an appropriate value should be specified and only flows with the specified source address will be contained in the result table. If the 'source' bit in the associated cswmFlowQueryMask is off, this object is ignored during the query. The type of this address is determined by the value of the cswmFlowQueryAddrType object. The default value of this object is all zeros.")


class _CswmFlowQueryGroup_Type(InetAddress):
    """Custom type cswmFlowQueryGroup based on InetAddress"""
    defaultHexValue = "00000000"


_CswmFlowQueryGroup_Type.__name__ = "InetAddress"
_CswmFlowQueryGroup_Object = MibTableColumn
cswmFlowQueryGroup = _CswmFlowQueryGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 6),
    _CswmFlowQueryGroup_Type()
)
cswmFlowQueryGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQueryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryGroup.setDescription("The multicast group Internet address of the queried flows. When the 'group' or 'groupmask' bit of cswmFlowQueryMask object in the same row is on, an appropriate value should be specified and only flows with the specified group address will be contained in the result table. If the 'group' and 'groupmask' bits in the associated cswmFlowQueryMask are both off, this object is ignored during the query. The type of this address is determined by the value of the cswmFlowQueryAddrType object. The default value of this object is all zeros.")


class _CswmFlowQueryGroupMask_Type(InetAddressPrefixLength):
    """Custom type cswmFlowQueryGroupMask based on InetAddressPrefixLength"""
    defaultValue = 0


_CswmFlowQueryGroupMask_Type.__name__ = "InetAddressPrefixLength"
_CswmFlowQueryGroupMask_Object = MibTableColumn
cswmFlowQueryGroupMask = _CswmFlowQueryGroupMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 7),
    _CswmFlowQueryGroupMask_Type()
)
cswmFlowQueryGroupMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQueryGroupMask.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryGroupMask.setDescription("The length of the Prefix associated with cswmFlowQueryGroup. When the 'groupmask' bit of cswmFlowQueryMask object in the same row is on, an appropriate value should be specified and only rows with the specied group address prefix will be returned in the result table. If the 'groupmask' bit in the associated cswmFlowQueryMask is off, this object is ignored during the query. A value of zero causes all addresses to match. This prefix length will be consistent with the type specified in cswmFlowQueryAddrType.")


class _CswmFlowQueryType_Type(Bits):
    """Custom type cswmFlowQueryType based on Bits"""
    namedValues = NamedValues(
        *(("perFlow", 0),
          ("oifList", 1),
          ("dfList", 2))
    )

_CswmFlowQueryType_Type.__name__ = "Bits"
_CswmFlowQueryType_Object = MibTableColumn
cswmFlowQueryType = _CswmFlowQueryType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 8),
    _CswmFlowQueryType_Type()
)
cswmFlowQueryType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQueryType.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryType.setDescription("This object is used to set up the query type for the multicast flows of interest. If the 'perFlow' BIT is set, then, the entries matching this query will be returned in in cswmFlowResultTable. If the 'perFlow' BIT is not set, then only the total number of flows matching this query are computed and returned in cswmFlowQueryTotalFlows, and there will be no entries matching this query in cswmFlowResultTable. If the 'oifList' BIT is set, then the Outgoing Interface (OIF) list is generated for each flow and populated in cswmFlowResultTable. If the 'dfList' BIT is set, then the Designated Forwarder (DF) interfaces list is generated for each flow and populated in cswmFlowResultTable.")


class _CswmFlowQueryEntityIndex_Type(EntPhysicalIndexOrZero):
    """Custom type cswmFlowQueryEntityIndex based on EntPhysicalIndexOrZero"""
    defaultValue = 0


_CswmFlowQueryEntityIndex_Type.__name__ = "EntPhysicalIndexOrZero"
_CswmFlowQueryEntityIndex_Object = MibTableColumn
cswmFlowQueryEntityIndex = _CswmFlowQueryEntityIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 9),
    _CswmFlowQueryEntityIndex_Type()
)
cswmFlowQueryEntityIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQueryEntityIndex.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryEntityIndex.setDescription("This object identifies the switching engine for which the query is issued. When the value of this object is 0, the query is performed on the switching engine of the active supervisor.")


class _CswmFlowQuerySkipNFlows_Type(Integer32):
    """Custom type cswmFlowQuerySkipNFlows based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CswmFlowQuerySkipNFlows_Type.__name__ = "Integer32"
_CswmFlowQuerySkipNFlows_Object = MibTableColumn
cswmFlowQuerySkipNFlows = _CswmFlowQuerySkipNFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 10),
    _CswmFlowQuerySkipNFlows_Type()
)
cswmFlowQuerySkipNFlows.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQuerySkipNFlows.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQuerySkipNFlows.setDescription("The number of searched flows to be skipped before storing any multicast flows in cswmFlowResultTable, when the 'perFlow' bit is set in cswmFlowQueryType. This object can be used along with cswmFlowMcastQueryMoreRows object to skip previously found flows and only query the remaining flows in the table. Note that due to the dynamical nature of the L3 flows, the queried flows may be missed or repeated by setting this object.")


class _CswmFlowQueryTotalFlows_Type(Integer32):
    """Custom type cswmFlowQueryTotalFlows based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CswmFlowQueryTotalFlows_Type.__name__ = "Integer32"
_CswmFlowQueryTotalFlows_Object = MibTableColumn
cswmFlowQueryTotalFlows = _CswmFlowQueryTotalFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 11),
    _CswmFlowQueryTotalFlows_Type()
)
cswmFlowQueryTotalFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowQueryTotalFlows.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryTotalFlows.setDescription("The number of flows matching the query criteria. The value of this object will be zero when the 'perFlow' bit is set in cswmFlowQueryType.")


class _CswmFlowMcastQueryRows_Type(Integer32):
    """Custom type cswmFlowMcastQueryRows based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CswmFlowMcastQueryRows_Type.__name__ = "Integer32"
_CswmFlowMcastQueryRows_Object = MibTableColumn
cswmFlowMcastQueryRows = _CswmFlowMcastQueryRows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 12),
    _CswmFlowMcastQueryRows_Type()
)
cswmFlowMcastQueryRows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowMcastQueryRows.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowMcastQueryRows.setDescription("Indicating the status of the query by following values: -1 - Either the query has not been started or the agent is still processing this query instance. It is the default value when the row is instantiated. 0..2147483647 - The search has ended and this is the number of rows in the cswmFlowResultTable, resulting from this query.")
_CswmFlowMcastQueryMoreRows_Type = TruthValue
_CswmFlowMcastQueryMoreRows_Object = MibTableColumn
cswmFlowMcastQueryMoreRows = _CswmFlowMcastQueryMoreRows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 13),
    _CswmFlowMcastQueryMoreRows_Type()
)
cswmFlowMcastQueryMoreRows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowMcastQueryMoreRows.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowMcastQueryMoreRows.setDescription("If the value of the object is true when there are more entries available matching this query criteria, than the ones returned in cswmFlowResultTable.")
_CswmFlowQueryOwner_Type = SnmpAdminString
_CswmFlowQueryOwner_Object = MibTableColumn
cswmFlowQueryOwner = _CswmFlowQueryOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 14),
    _CswmFlowQueryOwner_Type()
)
cswmFlowQueryOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQueryOwner.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryOwner.setDescription("The manager entity that configured this entry and is therefore using the resources assigned to it. It is used to model an administratively assigned name of the owner of a resource. It is recommended that this object have one or more the following information: IP address, management station name, network manager's name, location, or phone number.")
_CswmFlowQueryCreateTime_Type = TimeStamp
_CswmFlowQueryCreateTime_Object = MibTableColumn
cswmFlowQueryCreateTime = _CswmFlowQueryCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 15),
    _CswmFlowQueryCreateTime_Type()
)
cswmFlowQueryCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowQueryCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryCreateTime.setDescription("Time when this query was created.")


class _CswmFlowQueryStorage_Type(StorageType):
    """Custom type cswmFlowQueryStorage based on StorageType"""
    defaultValue = 2


_CswmFlowQueryStorage_Type.__name__ = "StorageType"
_CswmFlowQueryStorage_Object = MibTableColumn
cswmFlowQueryStorage = _CswmFlowQueryStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 16),
    _CswmFlowQueryStorage_Type()
)
cswmFlowQueryStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQueryStorage.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryStorage.setDescription("The storage type for this conceptual row.")
_CswmFlowQueryStatus_Type = RowStatus
_CswmFlowQueryStatus_Object = MibTableColumn
cswmFlowQueryStatus = _CswmFlowQueryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 2, 1, 17),
    _CswmFlowQueryStatus_Type()
)
cswmFlowQueryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cswmFlowQueryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryStatus.setDescription("The status object used to manage rows in this table. When set to 'active', the query to search for l3 multicast flows is initiated. Once a row becomes active, values within the row cannot be modified, except by deleting and re-creating the row.")
_CswmFlowResultTable_Object = MibTable
cswmFlowResultTable = _CswmFlowResultTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3)
)
if mibBuilder.loadTexts:
    cswmFlowResultTable.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultTable.setDescription("A table containing current IP multicast flow information corresponding to all the completed queries set up in the cswmFlowQueryTable, that were initiated on the switch engine(s) with the 'perFlow' bit set in cswmFlowQueryType. The query result will not become available until the current search completes.")
_CswmFlowResultEntry_Object = MibTableRow
cswmFlowResultEntry = _CswmFlowResultEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1)
)
cswmFlowResultEntry.setIndexNames(
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryIndex"),
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultIndex"),
)
if mibBuilder.loadTexts:
    cswmFlowResultEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultEntry.setDescription("A conceptual row of cswmFlowResultTable, containing information about an IP multicast layer 3 flow that matchs the search criteria set in the corresponding row of cswmFlowQueryTable. This row instance is indexed by the query index (cswmFlowQueryIndex), and data entry index (cswmFlowResultIndex).")


class _CswmFlowResultIndex_Type(Unsigned32):
    """Custom type cswmFlowResultIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CswmFlowResultIndex_Type.__name__ = "Unsigned32"
_CswmFlowResultIndex_Object = MibTableColumn
cswmFlowResultIndex = _CswmFlowResultIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1, 1),
    _CswmFlowResultIndex_Type()
)
cswmFlowResultIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswmFlowResultIndex.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultIndex.setDescription("A positive integer which uniquely identify a result entry matching a particular query.")
_CswmFlowResultMvrf_Type = MplsVpnId
_CswmFlowResultMvrf_Object = MibTableColumn
cswmFlowResultMvrf = _CswmFlowResultMvrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1, 2),
    _CswmFlowResultMvrf_Type()
)
cswmFlowResultMvrf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultMvrf.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultMvrf.setDescription("The MVRF to which this flow belongs to.")
_CswmFlowResultAddrType_Type = InetAddressType
_CswmFlowResultAddrType_Object = MibTableColumn
cswmFlowResultAddrType = _CswmFlowResultAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1, 3),
    _CswmFlowResultAddrType_Type()
)
cswmFlowResultAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultAddrType.setDescription("The Internet address type of cswmFlowResultGroup, cswmFlowResultGroupMask and cswmFlowResultSource.")
_CswmFlowResultGroup_Type = InetAddress
_CswmFlowResultGroup_Object = MibTableColumn
cswmFlowResultGroup = _CswmFlowResultGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1, 4),
    _CswmFlowResultGroup_Type()
)
cswmFlowResultGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultGroup.setDescription("The group address of the multicast layer 3 flow.")
_CswmFlowResultGroupMask_Type = InetAddressPrefixLength
_CswmFlowResultGroupMask_Object = MibTableColumn
cswmFlowResultGroupMask = _CswmFlowResultGroupMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1, 5),
    _CswmFlowResultGroupMask_Type()
)
cswmFlowResultGroupMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultGroupMask.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultGroupMask.setDescription("The length of the Prefix associated with cswmFlowResultGroup. A value of zero causes all addresses to match. This prefix length will be consistent with the type specified in cswmFlowResultAddrType.")
_CswmFlowResultSource_Type = InetAddress
_CswmFlowResultSource_Object = MibTableColumn
cswmFlowResultSource = _CswmFlowResultSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1, 6),
    _CswmFlowResultSource_Type()
)
cswmFlowResultSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultSource.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultSource.setDescription("The source address of the multicast layer 3 flow.")


class _CswmFlowResultFlags_Type(Bits):
    """Custom type cswmFlowResultFlags based on Bits"""
    namedValues = NamedValues(
        *(("copy", 0),
          ("punt", 1),
          ("ineligible", 2),
          ("hwFail", 3),
          ("bidir", 4))
    )

_CswmFlowResultFlags_Type.__name__ = "Bits"
_CswmFlowResultFlags_Object = MibTableColumn
cswmFlowResultFlags = _CswmFlowResultFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1, 7),
    _CswmFlowResultFlags_Type()
)
cswmFlowResultFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultFlags.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultFlags.setDescription("This object indicates the corresponding flags for this flow: 'copy' - indicates that traffic is copied to CPU and forwarded in hardware. 'punt' - indicates that traffic is punted to CPU and forwarded in software. 'ineligible' - indicates that this flow is ineligible for hardware installation. 'hwFail' - indicates that this flow failed to install in hardware. 'bidir' - indicates that this flow is a Bidir flow.")
_CswmFlowResultRpfInterface_Type = InterfaceIndexOrZero
_CswmFlowResultRpfInterface_Object = MibTableColumn
cswmFlowResultRpfInterface = _CswmFlowResultRpfInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1, 8),
    _CswmFlowResultRpfInterface_Type()
)
cswmFlowResultRpfInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultRpfInterface.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultRpfInterface.setDescription("This object represents either the InterfaceIndex of RPF interface for a RPF flow or 0 (zero). The value of zero means that this flow is a non-RPF flow.")
_CswmFlowResultPackets_Type = Counter64
_CswmFlowResultPackets_Object = MibTableColumn
cswmFlowResultPackets = _CswmFlowResultPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1, 11),
    _CswmFlowResultPackets_Type()
)
cswmFlowResultPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultPackets.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultPackets.setDescription("The total number of multicast traffic packets forwarded for this flow.")
_CswmFlowResultOctets_Type = Counter64
_CswmFlowResultOctets_Object = MibTableColumn
cswmFlowResultOctets = _CswmFlowResultOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 3, 1, 12),
    _CswmFlowResultOctets_Type()
)
cswmFlowResultOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultOctets.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultOctets.setDescription("The total number of multicast traffic octets forwarded for this flow.")
_CswmFlowResultOIFTable_Object = MibTable
cswmFlowResultOIFTable = _CswmFlowResultOIFTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 4)
)
if mibBuilder.loadTexts:
    cswmFlowResultOIFTable.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultOIFTable.setDescription("A table containing list of OIF for a flow listed in cswmFlowResultTable.")
_CswmFlowResultOIFEntry_Object = MibTableRow
cswmFlowResultOIFEntry = _CswmFlowResultOIFEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 4, 1)
)
cswmFlowResultOIFEntry.setIndexNames(
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryIndex"),
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultIndex"),
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultOIFIndex"),
)
if mibBuilder.loadTexts:
    cswmFlowResultOIFEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultOIFEntry.setDescription("A conceptual row of cswmFlowResultOIFTable, containing information about the list of OIF for a flow listed in cswmFlowResultTable. An entry is created only when the 'oifList' bit is set in cswmFlowQueryType.")


class _CswmFlowResultOIFIndex_Type(Unsigned32):
    """Custom type cswmFlowResultOIFIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CswmFlowResultOIFIndex_Type.__name__ = "Unsigned32"
_CswmFlowResultOIFIndex_Object = MibTableColumn
cswmFlowResultOIFIndex = _CswmFlowResultOIFIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 4, 1, 1),
    _CswmFlowResultOIFIndex_Type()
)
cswmFlowResultOIFIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswmFlowResultOIFIndex.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultOIFIndex.setDescription("A positive integer which uniquely identifies a list of OIF for a particular result flow matching a particular query.")
_CswmFlowResultOIFIntList_Type = CiscoInterfaceIndexList
_CswmFlowResultOIFIntList_Object = MibTableColumn
cswmFlowResultOIFIntList = _CswmFlowResultOIFIntList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 4, 1, 2),
    _CswmFlowResultOIFIntList_Type()
)
cswmFlowResultOIFIntList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultOIFIntList.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultOIFIntList.setDescription("The object lists the ifIndex for a set of 64 OIF for a particular flow.")
_CswmFlowResultDFTable_Object = MibTable
cswmFlowResultDFTable = _CswmFlowResultDFTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 5)
)
if mibBuilder.loadTexts:
    cswmFlowResultDFTable.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultDFTable.setDescription("A table containing list of DF interfaces for a flow listed in cswmFlowResultTable.")
_CswmFlowResultDFEntry_Object = MibTableRow
cswmFlowResultDFEntry = _CswmFlowResultDFEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 5, 1)
)
cswmFlowResultDFEntry.setIndexNames(
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryIndex"),
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultIndex"),
    (0, "CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultDFIndex"),
)
if mibBuilder.loadTexts:
    cswmFlowResultDFEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultDFEntry.setDescription("A conceptual row of cswmFlowResultDFTable, containing information about the list of DF Interfaces for a flow listed in cswmFlowResultTable. An entry is created only when the 'dfList' bit is set in cswmFlowQueryType.")


class _CswmFlowResultDFIndex_Type(Unsigned32):
    """Custom type cswmFlowResultDFIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CswmFlowResultDFIndex_Type.__name__ = "Unsigned32"
_CswmFlowResultDFIndex_Object = MibTableColumn
cswmFlowResultDFIndex = _CswmFlowResultDFIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 5, 1, 1),
    _CswmFlowResultDFIndex_Type()
)
cswmFlowResultDFIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswmFlowResultDFIndex.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultDFIndex.setDescription("A positive integer which uniquely identifies a list of DF interfaces for a particular flow matching a particular query.")
_CswmFlowResultDFIntList_Type = CiscoInterfaceIndexList
_CswmFlowResultDFIntList_Object = MibTableColumn
cswmFlowResultDFIntList = _CswmFlowResultDFIntList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 1, 7, 5, 1, 2),
    _CswmFlowResultDFIntList_Type()
)
cswmFlowResultDFIntList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswmFlowResultDFIntList.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowResultDFIntList.setDescription("The object lists the ifIndex for a set of 64 DF interfaces for a particular flow.")
_CswmMIBConform_ObjectIdentity = ObjectIdentity
cswmMIBConform = _CswmMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2)
)
_CswmMIBCompliances_ObjectIdentity = ObjectIdentity
cswmMIBCompliances = _CswmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 1)
)
_CswmMIBGroups_ObjectIdentity = ObjectIdentity
cswmMIBGroups = _CswmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2)
)

# Managed Objects groups

cswmGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2, 1)
)
cswmGlobalGroup.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmMvpnHwSwitchingStatus"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmVrfLiteStatus"))
)
if mibBuilder.loadTexts:
    cswmGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmGlobalGroup.setDescription("A collection of objects providing global multicast information and configuration.")

cswmConsistCheckGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2, 2)
)
cswmConsistCheckGroup.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmMRouteConsistCheck"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmProcessorConsistCheck"))
)
if mibBuilder.loadTexts:
    cswmConsistCheckGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmConsistCheckGroup.setDescription("A collection of objects providing multicast consitency check information and configuration.")

cswmReplicationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2, 3)
)
cswmReplicationGroup.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmReplCapability"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmReplConfigCurMode"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmReplConfigAutoDetect"))
)
if mibBuilder.loadTexts:
    cswmReplicationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmReplicationGroup.setDescription("A collection of objects providing multicast replication information and configuration.")

cswmMvrfStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2, 4)
)
cswmMvrfStatsGroup.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfTotalFlows"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfPartialFlows"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfRpfMfdFlows"))
)
if mibBuilder.loadTexts:
    cswmMvrfStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfStatsGroup.setDescription("A collection of objects providing MVRF statistics.")

cswmBiDirPimDfUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2, 5)
)
cswmBiDirPimDfUsageGroup.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmBiDirPimDfUsed"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmBiDirPimDfTotal"))
)
if mibBuilder.loadTexts:
    cswmBiDirPimDfUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmBiDirPimDfUsageGroup.setDescription("A collection of objects providing Bi-directional PIM Designated Forwarder database Usage information.")

cswmLtlUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2, 6)
)
cswmLtlUsageGroup.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmLtlUsed"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmLtlTotal"))
)
if mibBuilder.loadTexts:
    cswmLtlUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmLtlUsageGroup.setDescription("A collection of objects providing Multicast LTL usage information.")

cswmGlobalReplicationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2, 7)
)
cswmGlobalReplicationGroup.setObjects(
    ("CISCO-SWITCH-MULTICAST-MIB", "cswmGlobalReplcationMode")
)
if mibBuilder.loadTexts:
    cswmGlobalReplicationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmGlobalReplicationGroup.setDescription("A collection of objects providing multicast global replication information and configuration.")

cswmMvrfBiDirPimDfUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2, 8)
)
cswmMvrfBiDirPimDfUsageGroup.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfBiDirPimDfUsed"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfBiDirPimDfTotal"))
)
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmMvrfBiDirPimDfUsageGroup.setDescription("A collection of objects providing Bi-directional PIM Designated Forwarder database Usage information for each MVRF available on the device.")

cswmForwardingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2, 9)
)
cswmForwardingGroup.setObjects(
    ("CISCO-SWITCH-MULTICAST-MIB", "cswmForwardingEnabled")
)
if mibBuilder.loadTexts:
    cswmForwardingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmForwardingGroup.setDescription("A collection of objects providing multicast forwarding information and configuration.")

cswmFlowQueryResultGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 2, 10)
)
cswmFlowQueryResultGroup.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowMaxQueries"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryMask"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryAddrType"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQuerySource"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryGroupMask"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryType"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryMvrf"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryEntityIndex"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQuerySkipNFlows"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryTotalFlows"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowMcastQueryRows"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowMcastQueryMoreRows"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryOwner"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryCreateTime"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryStorage"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryStatus"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultMvrf"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultAddrType"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultGroupMask"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultSource"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultFlags"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultPackets"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultOctets"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultRpfInterface"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultOIFIntList"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowResultDFIntList"))
)
if mibBuilder.loadTexts:
    cswmFlowQueryResultGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswmFlowQueryResultGroup.setDescription("A collection of objects for querying l3 multicast flows.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cswmMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 1, 1)
)
cswmMIBCompliance.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmGlobalGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmConsistCheckGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmReplicationGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfStatsGroup"))
)
if mibBuilder.loadTexts:
    cswmMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cswmMIBCompliance.setDescription("The compliance statement for the CISCO-SWITCH-MULTICAST-MIB. OBJECT cswmReplConfigAddrType SYNTAX InetAddressType { ipv4(1), ipv6(2) } DESCRIPTION An implementation is only required to support IPv4 and IPv6 addresses.")

cswmMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 1, 2)
)
cswmMIBCompliance2.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmGlobalGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmConsistCheckGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmReplicationGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfStatsGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmBiDirPimDfUsageGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmLtlUsageGroup"))
)
if mibBuilder.loadTexts:
    cswmMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cswmMIBCompliance2.setDescription("The compliance statement for the CISCO-SWITCH-MULTICAST-MIB. OBJECT cswmReplConfigAddrType SYNTAX InetAddressType { ipv4(1), ipv6(2) } DESCRIPTION An implementation is only required to support IPv4 and IPv6 addresses.")

cswmMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 504, 2, 1, 3)
)
cswmMIBCompliance3.setObjects(
      *(("CISCO-SWITCH-MULTICAST-MIB", "cswmGlobalGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmConsistCheckGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmReplicationGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfStatsGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmBiDirPimDfUsageGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmLtlUsageGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmGlobalReplicationGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmMvrfBiDirPimDfUsageGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmForwardingGroup"),
        ("CISCO-SWITCH-MULTICAST-MIB", "cswmFlowQueryResultGroup"))
)
if mibBuilder.loadTexts:
    cswmMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswmMIBCompliance3.setDescription("The compliance statement for the CISCO-SWITCH-MULTICAST-MIB. OBJECT cswmReplConfigAddrType SYNTAX InetAddressType { ipv4(1), ipv6(2) } DESCRIPTION An implementation is only required to support IPv4 and IPv6 addresses.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SWITCH-MULTICAST-MIB",
    **{"ciscoSwitchMulticastMIB": ciscoSwitchMulticastMIB,
       "cswmMIBNotifs": cswmMIBNotifs,
       "cswmMIBObjects": cswmMIBObjects,
       "cswmGlobal": cswmGlobal,
       "cswmMvpnHwSwitchingStatus": cswmMvpnHwSwitchingStatus,
       "cswmVrfLiteStatus": cswmVrfLiteStatus,
       "cswmMRouteConsistCheck": cswmMRouteConsistCheck,
       "cswmProcessorConsistCheck": cswmProcessorConsistCheck,
       "cswmReplication": cswmReplication,
       "cswmReplCapabilityTable": cswmReplCapabilityTable,
       "cswmReplCapabilityEntry": cswmReplCapabilityEntry,
       "cswmReplCapability": cswmReplCapability,
       "cswmReplConfigTable": cswmReplConfigTable,
       "cswmReplConfigEntry": cswmReplConfigEntry,
       "cswmReplConfigAddrType": cswmReplConfigAddrType,
       "cswmReplConfigCurMode": cswmReplConfigCurMode,
       "cswmReplConfigAutoDetect": cswmReplConfigAutoDetect,
       "cswmGlobalReplcationMode": cswmGlobalReplcationMode,
       "cswmMvrfStats": cswmMvrfStats,
       "cswmMvrfStatsTable": cswmMvrfStatsTable,
       "cswmMvrfStatsEntry": cswmMvrfStatsEntry,
       "cswmMvrfName": cswmMvrfName,
       "cswmMvrfTotalFlows": cswmMvrfTotalFlows,
       "cswmMvrfPartialFlows": cswmMvrfPartialFlows,
       "cswmMvrfRpfMfdFlows": cswmMvrfRpfMfdFlows,
       "cswmBiDirPimDfStats": cswmBiDirPimDfStats,
       "cswmBiDirPimDfUsed": cswmBiDirPimDfUsed,
       "cswmBiDirPimDfTotal": cswmBiDirPimDfTotal,
       "cswmMvrfBiDirPimDfUsageTable": cswmMvrfBiDirPimDfUsageTable,
       "cswmMvrfBiDirPimDfUsageEntry": cswmMvrfBiDirPimDfUsageEntry,
       "cswmMvrfBiDirPimDfAddrType": cswmMvrfBiDirPimDfAddrType,
       "cswmMvrfBiDirPimDfUsed": cswmMvrfBiDirPimDfUsed,
       "cswmMvrfBiDirPimDfTotal": cswmMvrfBiDirPimDfTotal,
       "cswmLtlStats": cswmLtlStats,
       "cswmLtlUsed": cswmLtlUsed,
       "cswmLtlTotal": cswmLtlTotal,
       "cswmForwarding": cswmForwarding,
       "cswmForwardingTable": cswmForwardingTable,
       "cswmForwardingEntry": cswmForwardingEntry,
       "cswmInterfaceIndex": cswmInterfaceIndex,
       "cswmForwardingAddrType": cswmForwardingAddrType,
       "cswmForwardingEnabled": cswmForwardingEnabled,
       "cswmFlowQueryResult": cswmFlowQueryResult,
       "cswmFlowMaxQueries": cswmFlowMaxQueries,
       "cswmFlowQueryTable": cswmFlowQueryTable,
       "cswmFlowQueryEntry": cswmFlowQueryEntry,
       "cswmFlowQueryIndex": cswmFlowQueryIndex,
       "cswmFlowQueryMask": cswmFlowQueryMask,
       "cswmFlowQueryMvrf": cswmFlowQueryMvrf,
       "cswmFlowQueryAddrType": cswmFlowQueryAddrType,
       "cswmFlowQuerySource": cswmFlowQuerySource,
       "cswmFlowQueryGroup": cswmFlowQueryGroup,
       "cswmFlowQueryGroupMask": cswmFlowQueryGroupMask,
       "cswmFlowQueryType": cswmFlowQueryType,
       "cswmFlowQueryEntityIndex": cswmFlowQueryEntityIndex,
       "cswmFlowQuerySkipNFlows": cswmFlowQuerySkipNFlows,
       "cswmFlowQueryTotalFlows": cswmFlowQueryTotalFlows,
       "cswmFlowMcastQueryRows": cswmFlowMcastQueryRows,
       "cswmFlowMcastQueryMoreRows": cswmFlowMcastQueryMoreRows,
       "cswmFlowQueryOwner": cswmFlowQueryOwner,
       "cswmFlowQueryCreateTime": cswmFlowQueryCreateTime,
       "cswmFlowQueryStorage": cswmFlowQueryStorage,
       "cswmFlowQueryStatus": cswmFlowQueryStatus,
       "cswmFlowResultTable": cswmFlowResultTable,
       "cswmFlowResultEntry": cswmFlowResultEntry,
       "cswmFlowResultIndex": cswmFlowResultIndex,
       "cswmFlowResultMvrf": cswmFlowResultMvrf,
       "cswmFlowResultAddrType": cswmFlowResultAddrType,
       "cswmFlowResultGroup": cswmFlowResultGroup,
       "cswmFlowResultGroupMask": cswmFlowResultGroupMask,
       "cswmFlowResultSource": cswmFlowResultSource,
       "cswmFlowResultFlags": cswmFlowResultFlags,
       "cswmFlowResultRpfInterface": cswmFlowResultRpfInterface,
       "cswmFlowResultPackets": cswmFlowResultPackets,
       "cswmFlowResultOctets": cswmFlowResultOctets,
       "cswmFlowResultOIFTable": cswmFlowResultOIFTable,
       "cswmFlowResultOIFEntry": cswmFlowResultOIFEntry,
       "cswmFlowResultOIFIndex": cswmFlowResultOIFIndex,
       "cswmFlowResultOIFIntList": cswmFlowResultOIFIntList,
       "cswmFlowResultDFTable": cswmFlowResultDFTable,
       "cswmFlowResultDFEntry": cswmFlowResultDFEntry,
       "cswmFlowResultDFIndex": cswmFlowResultDFIndex,
       "cswmFlowResultDFIntList": cswmFlowResultDFIntList,
       "cswmMIBConform": cswmMIBConform,
       "cswmMIBCompliances": cswmMIBCompliances,
       "cswmMIBCompliance": cswmMIBCompliance,
       "cswmMIBCompliance2": cswmMIBCompliance2,
       "cswmMIBCompliance3": cswmMIBCompliance3,
       "cswmMIBGroups": cswmMIBGroups,
       "cswmGlobalGroup": cswmGlobalGroup,
       "cswmConsistCheckGroup": cswmConsistCheckGroup,
       "cswmReplicationGroup": cswmReplicationGroup,
       "cswmMvrfStatsGroup": cswmMvrfStatsGroup,
       "cswmBiDirPimDfUsageGroup": cswmBiDirPimDfUsageGroup,
       "cswmLtlUsageGroup": cswmLtlUsageGroup,
       "cswmGlobalReplicationGroup": cswmGlobalReplicationGroup,
       "cswmMvrfBiDirPimDfUsageGroup": cswmMvrfBiDirPimDfUsageGroup,
       "cswmForwardingGroup": cswmForwardingGroup,
       "cswmFlowQueryResultGroup": cswmFlowQueryResultGroup}
)
