# SNMP MIB module (CISCO-ASN-GATEWAY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ASN-GATEWAY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:46 2026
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

(CiscoAlarmSeverity,
 EntPhysicalIndexOrZero) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoAlarmSeverity",
    "EntPhysicalIndexOrZero")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoAgwMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638)
)
if mibBuilder.loadTexts:
    ciscoAgwMIB.setRevisions(
        ("2009-05-26 00:00",
         "2008-04-22 00:00",
         "2008-03-24 00:00",
         "2007-09-26 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAgwMIB.setLastUpdated("200905260000Z")
if mibBuilder.loadTexts:
    ciscoAgwMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAgwMIB.setContactInfo("Cisco Systems Customer Service Postal:170 W. Tasman Drive San Jose, CA 95134 USA Tel:+1 800 553-NETS E-mail:cs-asngw@cisco.com")
if mibBuilder.loadTexts:
    ciscoAgwMIB.setDescription("This module manages Cisco's WiMAX ASN Gateway (ASN-GW). A WiMAX network supports wireless data communication through WiMAX radio (802.16) technology. The high level architecture of a first generation WiMAX network with the respective protocols for each interface is shown below: +--------------------------------------------------------+ | R2 | +------+ +------+ +--------+ | | | R1 | | R6 | | | | MS |--------| BS |---------| ASN-GW | | | | | | | |---+ | +------+ +------+ +--------+ | | | | | R3 |-----| R8 | R4 | |----------| CSN | | | | |-----| +------+ +------+ +--------+ | | | | R1 | | R6 | |---+ | | MS |--------| BS |---------| ASN-GW | | | | | | | | | +------+ +------+ +--------+ R2 | | | +--------------------------------------------------------+ The diagram below depicts the relation of the subscriber to the session and flows: +--------+ -Flow (connected via data path) | ASN-GW | - Subscriber -Session -Flow (connected via data path) +--------+ | -Flow (connected via data path) | -Flow (connected via data path) | +--- (connected via signaling path) A subscriber initiates a call from a MS. A session is created between the BS and the ASN-GW for that call. Multiple flows can be created for the session with different QOS parameters. For example one flow can created for a voice stream and another for data. Data paths are created between the BS and ASN-GW to forward the data packets of the created flows. When the first subscriber from any MS connected to a BS initiates a call via the BS to the ASN-GW, a signaling path is created between the BS and the ASN-GW. There is only one signaling path between each BS and ASN-GW. Signaling paths and base stations can be used interchangeably. The signaling and data paths remains active as long as there are subscribers connected to the ASN-GW from any MS connected to the BS. If a path has no session/flow connected, it will be purged after a certain period of time. This situation can occur when all subscribers on a certain path are disconnected. A subscriber disconnecting from a certain path does not indicate that the subscriber has left the network, it could simply be handing off to a different path. The IP addresses of the signaling and data paths can be the same or different both in the BS side and in the ASN-GW side. +--------+ +--------+ | Base | | ASN-GW | | Station| | | | | SigPath | | | IP(B1)|<............>|IP(A1) | | | | | | | | | | | DataPath 1 | | | IP(B2)|<............>|IP(A2) | | | | | | | DataPath 2 | | | IP(B3)|<............>|IP(A3) | +--------+ +--------+ Relationships: Base Station 1 to many Mobile Stations ASN-GW 1 to many Base Stations Subscriber 1 to 1 Sessions Session 1 to many Flows Datapath 1 to many Flows Signaling Path 1 to 1 Base Station Acronyms and terms: AAA AAA refers to a framework that specifies the protocols procedures for authentications, authorizatitin and accounting associated with the user, MS and subscribed serviced. AGW ASN-GW ASN ASN (Access Service network) is defined as a complete set of network functions needed to provide radio access to a WiMAX subscriber. ASN-GW ASN-Gateway is a logical entity that represents an aggregation of Control Plane functional entities that are either paired with a corresponding function in the ASN (for e.g BS instance) a resident function is the CSN or another functions in the ASN. For every MS, a BS is associated with exactly one default ASN-GW. However, ASN-GW functions for every MS may be distributes amongst multiple ASN-GWs located in one or more ASNs. The ASN-GW utilizes Session Redudancy to ensure a backup ASN-GW is available in case the primary ASN-GW goes down. BS Base Station is a logical entity that represents an aggregation of Control Plane functional entities that are either paired with a corresponding function in the ASN (e.g. BS instance), a resident function in the CSN or a function in another ASN. The ASN-GW may also perform Bearer Plane routing or bridging function. BSID The Base Station Identifier is a global unique identifier for a WiMAX base station. CPE Customer Premise Equipment. CSN CSN (Connectivity Service Network) is defined as a set of network functions that provide IP connectivity services to the WiMAX subscribers. Data Path Corresponding to each subscriber, data paths are created to foward packets between the ASN-GW and the subscribers. DPID Data Path ID is used to identify the tunnel carrying MS traffic between ASN gateways or between the ASN gateway and base station. As of 8/28/07, only the GRE key is to be used as the DPID. Flow A service flow is a unidirectional logical flow between the network and the Subscriber Station. A service flow is created to handle a different QoS over the connection oriented MAC. A subscriber can have multiple service flows associated and each service flow is associcated with an uplink and downlink classifier. GRE Generic Routing Encapsulation. Refer to RFC 1701 for more details. LB Load Balancing Messages Messages are packets exchanged on the signaling paths. MS The Mobile Station is a generalized mobile equipment set providing connectivity between subscriber equipment and a base station (BS) The Mobile Station may be a host or a CPE type of device that can support multiple hosts. MSID The Mobile Station Identifier is the 802.16 identifier used for all subscriber stations, and is used in all the messages over R6. The identifier associates all requests from a mobile to the ASN-GW. Packets Packets are datagrams fowarded over the data paths. R1 Communication protocol between mobile and BS as per the air interface (PHY and MAC) specifications (IEEE P802.16d/e). R1 may include additional protocols related to the management plane. R2 The interface between the MS and CSN associated with Authentication, Services Authorization, IP Host Configuration management, and mobility management. This is a logical interface thus does not reflect a direct protocol interface between MS and CSN. R3 The interface between the ASN and the CSN to support AAA, policy enforcement and mobility management capabilities. It also encompasses the bearer plane methods (e.g., tunneling) to transfer IP data between the ASN and the CSN. R4 Communication protocol between ASN-GWs. R4 consists of a set of control and bearer plane protocols originating/terminating in various entities within the ASN that coordinate MS mobility between ASNs. In Release 1, R4 is the only interoperable interface between heterogeneous or dissimilar ASNs. R5 Consists of a set of control plane and bearer plane protocols for internetworking between CSNs operated by either the home or visited NSP. R6 Communication protocol between ASN-GW and BS R6 consists of a set of control and bearer plane protocols for communication between the BS and the ASN GW. The bearer plane consists of intra-ASN data path or inter-ASN tunnels between the BS and ASN-GW. The control plane includes protocols for IP tunnel management (establish, modify, and release) in accordance with the MS mobility events. R6 may also serve as a conduit for exchange of MAC states information between neighboring BSs. R8 Communication protocol between base stations. R8 consists of a set of control plane message flows and, in some situations, bearer plane data flows between the base stations to ensure fast and seamless handover. Bearer plane consists of protocols that allow the data transfer between Base Stations involved in handover of a certain MS. Control plane consists of the inter-BS communication protocol defined in IEEE 802.16 and additional set of protocols that allow controlling the data transfer between the Base Stations involved in handover of a certain MS. Session Session is a connection between one or more MS and a network element in order to exchange link-level frames or packets. SFID The service flow is identified using a SFID (Service Flow Identifier). Signaling Path A signaling path exists between the BS and ASN-GW, and is used for all signaling such as creating, dleteing, authenticating, as we as additional functions related to the subscriber. SR Session Redundancy Subscriber The 802.16 subscriber entity connects over the 802.16 airlink, and eventually results in the creation of the subscriber object at the ASN-GW. UHO Unpredicitive Handoff PMIP Proxy Mobile Internet Protocol HA Home Agent REFERENCE [1] WIMAX Forum Network Architecture, (Stage 3: Detailed Protocols and Procedures) Release 1.1.1 September 14, 2007.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoAgwMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoAgwMIBNotifs = _CiscoAgwMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 0)
)
_CiscoAgwMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAgwMIBObjects = _CiscoAgwMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1)
)
_CagwInstances_ObjectIdentity = ObjectIdentity
cagwInstances = _CagwInstances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 1)
)
_CagwInstanceTable_Object = MibTable
cagwInstanceTable = _CagwInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cagwInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cagwInstanceTable.setDescription("The ASN-GW Instance Table contains an entry for each physical ASN Gateway.")
_CagwInstanceEntry_Object = MibTableRow
cagwInstanceEntry = _CagwInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 1, 1, 1)
)
cagwInstanceEntry.setIndexNames(
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwInstanceIndex"),
)
if mibBuilder.loadTexts:
    cagwInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cagwInstanceEntry.setDescription("ASN-GW Instance entry.")
_CagwInstanceIndex_Type = Unsigned32
_CagwInstanceIndex_Object = MibTableColumn
cagwInstanceIndex = _CagwInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 1, 1, 1, 1),
    _CagwInstanceIndex_Type()
)
cagwInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cagwInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cagwInstanceIndex.setDescription("An index that uniquely represents each ASN Gateway per device. This index is assigned arbitrarily by the engine and is not saved over reboots.")
_CagwInstancePhysicalIndex_Type = EntPhysicalIndexOrZero
_CagwInstancePhysicalIndex_Object = MibTableColumn
cagwInstancePhysicalIndex = _CagwInstancePhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 1, 1, 1, 2),
    _CagwInstancePhysicalIndex_Type()
)
cagwInstancePhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwInstancePhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cagwInstancePhysicalIndex.setDescription("The entPhysicalIndex of the physical entity for which the ASN Gateway measurements in this entry are maintained. The exact type of this entity is described by its entPhysicalVendorType value.")
_CagwInstanceDescription_Type = SnmpAdminString
_CagwInstanceDescription_Object = MibTableColumn
cagwInstanceDescription = _CagwInstanceDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 1, 1, 1, 3),
    _CagwInstanceDescription_Type()
)
cagwInstanceDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwInstanceDescription.setStatus("current")
if mibBuilder.loadTexts:
    cagwInstanceDescription.setDescription("Description of the physical instance of the ASN-GW.")
_CagwInstanceVersion_Type = SnmpAdminString
_CagwInstanceVersion_Object = MibTableColumn
cagwInstanceVersion = _CagwInstanceVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 1, 1, 1, 4),
    _CagwInstanceVersion_Type()
)
cagwInstanceVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwInstanceVersion.setStatus("current")
if mibBuilder.loadTexts:
    cagwInstanceVersion.setDescription("The ASN-GW Software Version is currently: 1.0 Cisco ASN GW 1.0 has the following main features: - Fully support Cisco R6 Specification - DHCP support - EAP authentication support - Multiple hosts behind a MS - Uncontrolled/Controlled Handoff.")


class _CagwInstanceOperState_Type(Integer32):
    """Custom type cagwInstanceOperState based on Integer32"""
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


_CagwInstanceOperState_Type.__name__ = "Integer32"
_CagwInstanceOperState_Object = MibTableColumn
cagwInstanceOperState = _CagwInstanceOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 1, 1, 1, 5),
    _CagwInstanceOperState_Type()
)
cagwInstanceOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwInstanceOperState.setStatus("current")
if mibBuilder.loadTexts:
    cagwInstanceOperState.setDescription("The current operational state of the ASN-GW.")


class _CagwInstanceSessionRedundancyAdmin_Type(Integer32):
    """Custom type cagwInstanceSessionRedundancyAdmin based on Integer32"""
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


_CagwInstanceSessionRedundancyAdmin_Type.__name__ = "Integer32"
_CagwInstanceSessionRedundancyAdmin_Object = MibTableColumn
cagwInstanceSessionRedundancyAdmin = _CagwInstanceSessionRedundancyAdmin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 1, 1, 1, 6),
    _CagwInstanceSessionRedundancyAdmin_Type()
)
cagwInstanceSessionRedundancyAdmin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwInstanceSessionRedundancyAdmin.setStatus("current")
if mibBuilder.loadTexts:
    cagwInstanceSessionRedundancyAdmin.setDescription("Session Redundancy Enabled / Disabled. More information about redundancy can be obtained via the CISCO-RF-MIB.")
_CagwState_ObjectIdentity = ObjectIdentity
cagwState = _CagwState_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2)
)
_CagwStateTable_Object = MibTable
cagwStateTable = _CagwStateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cagwStateTable.setStatus("current")
if mibBuilder.loadTexts:
    cagwStateTable.setDescription("The State Table contains Statistics about the current state of the ASN-GW.")
_CagwStateEntry_Object = MibTableRow
cagwStateEntry = _CagwStateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1)
)
cagwStateEntry.setIndexNames(
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwInstanceIndex"),
)
if mibBuilder.loadTexts:
    cagwStateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cagwStateEntry.setDescription("ASN-GW statistics entry.")
_CagwMaximumBaseStations_Type = Integer32
_CagwMaximumBaseStations_Object = MibTableColumn
cagwMaximumBaseStations = _CagwMaximumBaseStations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 1),
    _CagwMaximumBaseStations_Type()
)
cagwMaximumBaseStations.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwMaximumBaseStations.setStatus("current")
if mibBuilder.loadTexts:
    cagwMaximumBaseStations.setUnits("base stations")
if mibBuilder.loadTexts:
    cagwMaximumBaseStations.setDescription("The maximum number of base stations that can be concurrently supported by this ASN-GW.")
_CagwMaximumSubscribers_Type = Integer32
_CagwMaximumSubscribers_Object = MibTableColumn
cagwMaximumSubscribers = _CagwMaximumSubscribers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 2),
    _CagwMaximumSubscribers_Type()
)
cagwMaximumSubscribers.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwMaximumSubscribers.setStatus("current")
if mibBuilder.loadTexts:
    cagwMaximumSubscribers.setUnits("subscribers")
if mibBuilder.loadTexts:
    cagwMaximumSubscribers.setDescription("The maximum number of subscribers that can be concurrently supported by this ASN-GW.")
_CagwMaximumFlowsPerSession_Type = Integer32
_CagwMaximumFlowsPerSession_Object = MibTableColumn
cagwMaximumFlowsPerSession = _CagwMaximumFlowsPerSession_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 3),
    _CagwMaximumFlowsPerSession_Type()
)
cagwMaximumFlowsPerSession.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwMaximumFlowsPerSession.setStatus("current")
if mibBuilder.loadTexts:
    cagwMaximumFlowsPerSession.setUnits("flows")
if mibBuilder.loadTexts:
    cagwMaximumFlowsPerSession.setDescription("The maximum number of flows allowed per session.")
_CagwCurrentBaseStations_Type = Gauge32
_CagwCurrentBaseStations_Object = MibTableColumn
cagwCurrentBaseStations = _CagwCurrentBaseStations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 4),
    _CagwCurrentBaseStations_Type()
)
cagwCurrentBaseStations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentBaseStations.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentBaseStations.setUnits("paths")
if mibBuilder.loadTexts:
    cagwCurrentBaseStations.setDescription("The current number of signaling paths to all Base Stations. There is one signaling path created between the ASN-GW and each base station, so the current number of signaling paths is equal to the number of base stations currently connected to the ASN-GW. Signaling paths and base stations are used interchangeably throughout this document.")
_CagwCurrentDataPaths_Type = Gauge32
_CagwCurrentDataPaths_Object = MibTableColumn
cagwCurrentDataPaths = _CagwCurrentDataPaths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 5),
    _CagwCurrentDataPaths_Type()
)
cagwCurrentDataPaths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentDataPaths.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentDataPaths.setUnits("paths")
if mibBuilder.loadTexts:
    cagwCurrentDataPaths.setDescription("The current number of data paths to all Base Stations.")
_CagwCurrentSubscribers_Type = Gauge32
_CagwCurrentSubscribers_Object = MibTableColumn
cagwCurrentSubscribers = _CagwCurrentSubscribers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 6),
    _CagwCurrentSubscribers_Type()
)
cagwCurrentSubscribers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentSubscribers.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentSubscribers.setUnits("subscribers")
if mibBuilder.loadTexts:
    cagwCurrentSubscribers.setDescription("The number of subscribers currently connected to this ASN-GW.")
_CagwCurrentSessions_Type = Gauge32
_CagwCurrentSessions_Object = MibTableColumn
cagwCurrentSessions = _CagwCurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 7),
    _CagwCurrentSessions_Type()
)
cagwCurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentSessions.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwCurrentSessions.setDescription("The number of sessions currently active on this ASN-GW.")
_CagwCurrentFlows_Type = Gauge32
_CagwCurrentFlows_Object = MibTableColumn
cagwCurrentFlows = _CagwCurrentFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 8),
    _CagwCurrentFlows_Type()
)
cagwCurrentFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentFlows.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cagwCurrentFlows.setDescription("The current number of flows for all sessions active on this ASN-GW.")
_CagwCurrentHosts_Type = Gauge32
_CagwCurrentHosts_Object = MibTableColumn
cagwCurrentHosts = _CagwCurrentHosts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 9),
    _CagwCurrentHosts_Type()
)
cagwCurrentHosts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentHosts.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentHosts.setUnits("hosts")
if mibBuilder.loadTexts:
    cagwCurrentHosts.setDescription("The current number of hosts connected to this ASN-GW.")
_CagwNetworkBehindMs_Type = Gauge32
_CagwNetworkBehindMs_Object = MibTableColumn
cagwNetworkBehindMs = _CagwNetworkBehindMs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 10),
    _CagwNetworkBehindMs_Type()
)
cagwNetworkBehindMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwNetworkBehindMs.setStatus("current")
if mibBuilder.loadTexts:
    cagwNetworkBehindMs.setUnits("mobile stations")
if mibBuilder.loadTexts:
    cagwNetworkBehindMs.setDescription("The number of mobile stations that may have a network behind them.")
_CagwPendingSignalingPkts_Type = Gauge32
_CagwPendingSignalingPkts_Object = MibTableColumn
cagwPendingSignalingPkts = _CagwPendingSignalingPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 11),
    _CagwPendingSignalingPkts_Type()
)
cagwPendingSignalingPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPendingSignalingPkts.setStatus("current")
if mibBuilder.loadTexts:
    cagwPendingSignalingPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPendingSignalingPkts.setDescription("The number of signaling packets currently pending on this ASN-GW.")
_CagwCurrentFramedRoutes_Type = Gauge32
_CagwCurrentFramedRoutes_Object = MibTableColumn
cagwCurrentFramedRoutes = _CagwCurrentFramedRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 12),
    _CagwCurrentFramedRoutes_Type()
)
cagwCurrentFramedRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentFramedRoutes.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentFramedRoutes.setUnits("routes")
if mibBuilder.loadTexts:
    cagwCurrentFramedRoutes.setDescription("The number of unique framed routes downloaded from AAA and inserted into the IP routing table on gateway at this instance. Insertion of framed route is enabled with the help of configuration CLI under user group on gateway.")
_CagwCurrentFramedRouteSubs_Type = Gauge32
_CagwCurrentFramedRouteSubs_Object = MibTableColumn
cagwCurrentFramedRouteSubs = _CagwCurrentFramedRouteSubs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 13),
    _CagwCurrentFramedRouteSubs_Type()
)
cagwCurrentFramedRouteSubs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentFramedRouteSubs.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentFramedRouteSubs.setUnits("subscribers")
if mibBuilder.loadTexts:
    cagwCurrentFramedRouteSubs.setDescription("The number of subscribers using framed routes that have been inserted in IP routing table on gateway.")
_CagwCurrentAutoProvSessions_Type = Gauge32
_CagwCurrentAutoProvSessions_Object = MibTableColumn
cagwCurrentAutoProvSessions = _CagwCurrentAutoProvSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 14),
    _CagwCurrentAutoProvSessions_Type()
)
cagwCurrentAutoProvSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentAutoProvSessions.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentAutoProvSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    cagwCurrentAutoProvSessions.setDescription("The number of auto-provisioned sessions on gateway. Auto-provisioning is disabled by default and can be enabled by using a configuration CLI under user group on gateway.")
_CagwCurrentSessionsWithIpPktsRedir_Type = Gauge32
_CagwCurrentSessionsWithIpPktsRedir_Object = MibTableColumn
cagwCurrentSessionsWithIpPktsRedir = _CagwCurrentSessionsWithIpPktsRedir_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 15),
    _CagwCurrentSessionsWithIpPktsRedir_Type()
)
cagwCurrentSessionsWithIpPktsRedir.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentSessionsWithIpPktsRedir.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentSessionsWithIpPktsRedir.setUnits("Sessions")
if mibBuilder.loadTexts:
    cagwCurrentSessionsWithIpPktsRedir.setDescription("The number of sessions with all uplink IP packets redirected by gateway.")
_CagwCurrentPmipEnabledSubs_Type = Gauge32
_CagwCurrentPmipEnabledSubs_Object = MibTableColumn
cagwCurrentPmipEnabledSubs = _CagwCurrentPmipEnabledSubs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 2, 1, 1, 16),
    _CagwCurrentPmipEnabledSubs_Type()
)
cagwCurrentPmipEnabledSubs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCurrentPmipEnabledSubs.setStatus("current")
if mibBuilder.loadTexts:
    cagwCurrentPmipEnabledSubs.setUnits("subscribers")
if mibBuilder.loadTexts:
    cagwCurrentPmipEnabledSubs.setDescription("The number of PMIP enabled subscribers currently connected to this ASN-GW.")
_CagwStatistics_ObjectIdentity = ObjectIdentity
cagwStatistics = _CagwStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3)
)
_CagwGlobalStatistics_ObjectIdentity = ObjectIdentity
cagwGlobalStatistics = _CagwGlobalStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1)
)
_CagwGlobalStatisticsTable_Object = MibTable
cagwGlobalStatisticsTable = _CagwGlobalStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    cagwGlobalStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cagwGlobalStatisticsTable.setDescription("The Global Statistics Table contains measurement for a particular ASN-Gateway.")
_CagwGlobalStatisticsEntry_Object = MibTableRow
cagwGlobalStatisticsEntry = _CagwGlobalStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1)
)
cagwGlobalStatisticsEntry.setIndexNames(
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwInstanceIndex"),
)
if mibBuilder.loadTexts:
    cagwGlobalStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cagwGlobalStatisticsEntry.setDescription("ASN-GW global statistics entry.")
_CagwCreatedSubscribers_Type = Counter32
_CagwCreatedSubscribers_Object = MibTableColumn
cagwCreatedSubscribers = _CagwCreatedSubscribers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 1),
    _CagwCreatedSubscribers_Type()
)
cagwCreatedSubscribers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCreatedSubscribers.setStatus("current")
if mibBuilder.loadTexts:
    cagwCreatedSubscribers.setUnits("subscribers")
if mibBuilder.loadTexts:
    cagwCreatedSubscribers.setDescription("The total number of subscribers created on this ASN-GW which include active and past subscribers.")
_CagwDeletedSubscribers_Type = Counter32
_CagwDeletedSubscribers_Object = MibTableColumn
cagwDeletedSubscribers = _CagwDeletedSubscribers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 2),
    _CagwDeletedSubscribers_Type()
)
cagwDeletedSubscribers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDeletedSubscribers.setStatus("current")
if mibBuilder.loadTexts:
    cagwDeletedSubscribers.setUnits("subscribers")
if mibBuilder.loadTexts:
    cagwDeletedSubscribers.setDescription("The total number of subscribers deleted on this ASN-GW.")
_CagwCreatedSessions_Type = Counter32
_CagwCreatedSessions_Object = MibTableColumn
cagwCreatedSessions = _CagwCreatedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 3),
    _CagwCreatedSessions_Type()
)
cagwCreatedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCreatedSessions.setStatus("current")
if mibBuilder.loadTexts:
    cagwCreatedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwCreatedSessions.setDescription("The total number of sessions created on this ASN-GW which include active and past sessions.")
_CagwDeletedSessions_Type = Counter32
_CagwDeletedSessions_Object = MibTableColumn
cagwDeletedSessions = _CagwDeletedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 4),
    _CagwDeletedSessions_Type()
)
cagwDeletedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDeletedSessions.setStatus("current")
if mibBuilder.loadTexts:
    cagwDeletedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwDeletedSessions.setDescription("The total number of sessions deleted on this ASN-GW.")
_CagwCreatedFlows_Type = Counter32
_CagwCreatedFlows_Object = MibTableColumn
cagwCreatedFlows = _CagwCreatedFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 5),
    _CagwCreatedFlows_Type()
)
cagwCreatedFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCreatedFlows.setStatus("current")
if mibBuilder.loadTexts:
    cagwCreatedFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cagwCreatedFlows.setDescription("The total number of flows created on this ASN-GW which include active and past flows.")
_CagwDeletedFlows_Type = Counter32
_CagwDeletedFlows_Object = MibTableColumn
cagwDeletedFlows = _CagwDeletedFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 6),
    _CagwDeletedFlows_Type()
)
cagwDeletedFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDeletedFlows.setStatus("current")
if mibBuilder.loadTexts:
    cagwDeletedFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cagwDeletedFlows.setDescription("The total number of flows deleted on this ASN-GW.")
_CagwCreatedHosts_Type = Counter32
_CagwCreatedHosts_Object = MibTableColumn
cagwCreatedHosts = _CagwCreatedHosts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 7),
    _CagwCreatedHosts_Type()
)
cagwCreatedHosts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCreatedHosts.setStatus("current")
if mibBuilder.loadTexts:
    cagwCreatedHosts.setUnits("hosts")
if mibBuilder.loadTexts:
    cagwCreatedHosts.setDescription("The total number of hosts created on this ASN-GW which include active and past hosts.")
_CagwDeletedHosts_Type = Counter32
_CagwDeletedHosts_Object = MibTableColumn
cagwDeletedHosts = _CagwDeletedHosts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 8),
    _CagwDeletedHosts_Type()
)
cagwDeletedHosts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDeletedHosts.setStatus("current")
if mibBuilder.loadTexts:
    cagwDeletedHosts.setUnits("hosts")
if mibBuilder.loadTexts:
    cagwDeletedHosts.setDescription("The total number of hosts deleted on this ASN-GW.")
_CagwCreatedBaseStations_Type = Counter32
_CagwCreatedBaseStations_Object = MibTableColumn
cagwCreatedBaseStations = _CagwCreatedBaseStations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 9),
    _CagwCreatedBaseStations_Type()
)
cagwCreatedBaseStations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCreatedBaseStations.setStatus("current")
if mibBuilder.loadTexts:
    cagwCreatedBaseStations.setUnits("paths")
if mibBuilder.loadTexts:
    cagwCreatedBaseStations.setDescription("The total number of signaling paths created on this ASN-GW which include active and past signaling paths.")
_CagwDeletedBaseStations_Type = Counter32
_CagwDeletedBaseStations_Object = MibTableColumn
cagwDeletedBaseStations = _CagwDeletedBaseStations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 10),
    _CagwDeletedBaseStations_Type()
)
cagwDeletedBaseStations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDeletedBaseStations.setStatus("current")
if mibBuilder.loadTexts:
    cagwDeletedBaseStations.setUnits("paths")
if mibBuilder.loadTexts:
    cagwDeletedBaseStations.setDescription("The total number of signaling paths deleted on this ASN-GW.")
_CagwCreatedDataPaths_Type = Counter32
_CagwCreatedDataPaths_Object = MibTableColumn
cagwCreatedDataPaths = _CagwCreatedDataPaths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 11),
    _CagwCreatedDataPaths_Type()
)
cagwCreatedDataPaths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCreatedDataPaths.setStatus("current")
if mibBuilder.loadTexts:
    cagwCreatedDataPaths.setUnits("paths")
if mibBuilder.loadTexts:
    cagwCreatedDataPaths.setDescription("The total number of data paths created on this ASN-GW which include active and past data paths.")
_CagwDeletedDataPaths_Type = Counter32
_CagwDeletedDataPaths_Object = MibTableColumn
cagwDeletedDataPaths = _CagwDeletedDataPaths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 12),
    _CagwDeletedDataPaths_Type()
)
cagwDeletedDataPaths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDeletedDataPaths.setStatus("current")
if mibBuilder.loadTexts:
    cagwDeletedDataPaths.setUnits("paths")
if mibBuilder.loadTexts:
    cagwDeletedDataPaths.setDescription("The total number of data paths deleted on this ASN-GW.")
_CagwProcessedSignalingPkts_Type = Counter32
_CagwProcessedSignalingPkts_Object = MibTableColumn
cagwProcessedSignalingPkts = _CagwProcessedSignalingPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 13),
    _CagwProcessedSignalingPkts_Type()
)
cagwProcessedSignalingPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwProcessedSignalingPkts.setStatus("current")
if mibBuilder.loadTexts:
    cagwProcessedSignalingPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cagwProcessedSignalingPkts.setDescription("The total number of signaling packets processed by this ASN-GW.")
_CagwRequeuedSignalingPkts_Type = Counter32
_CagwRequeuedSignalingPkts_Object = MibTableColumn
cagwRequeuedSignalingPkts = _CagwRequeuedSignalingPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 14),
    _CagwRequeuedSignalingPkts_Type()
)
cagwRequeuedSignalingPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwRequeuedSignalingPkts.setStatus("current")
if mibBuilder.loadTexts:
    cagwRequeuedSignalingPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cagwRequeuedSignalingPkts.setDescription("The total number of signaling packets that were requeued on this ASN-GW.")
_CagwCongestionSignalingPktsDrops_Type = Counter32
_CagwCongestionSignalingPktsDrops_Object = MibTableColumn
cagwCongestionSignalingPktsDrops = _CagwCongestionSignalingPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 15),
    _CagwCongestionSignalingPktsDrops_Type()
)
cagwCongestionSignalingPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCongestionSignalingPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwCongestionSignalingPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwCongestionSignalingPktsDrops.setDescription("The number of signaling packets dropped when too many signaling packets are queued. The current queu limit is 1000 packets.")
_CagwServiceDisabledSignalingPktsDrops_Type = Counter32
_CagwServiceDisabledSignalingPktsDrops_Object = MibTableColumn
cagwServiceDisabledSignalingPktsDrops = _CagwServiceDisabledSignalingPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 16),
    _CagwServiceDisabledSignalingPktsDrops_Type()
)
cagwServiceDisabledSignalingPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwServiceDisabledSignalingPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwServiceDisabledSignalingPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwServiceDisabledSignalingPktsDrops.setDescription("The number of signaling packets dropped due to service disabled.")
_CagwServiceNotReadySignalingPktsDrops_Type = Counter32
_CagwServiceNotReadySignalingPktsDrops_Object = MibTableColumn
cagwServiceNotReadySignalingPktsDrops = _CagwServiceNotReadySignalingPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 17),
    _CagwServiceNotReadySignalingPktsDrops_Type()
)
cagwServiceNotReadySignalingPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwServiceNotReadySignalingPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwServiceNotReadySignalingPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwServiceNotReadySignalingPktsDrops.setDescription("The number of signaling packets dropped while in non-Active state for redundant configuration.")
_CagwEncapErrorSignalingPktsDrops_Type = Counter32
_CagwEncapErrorSignalingPktsDrops_Object = MibTableColumn
cagwEncapErrorSignalingPktsDrops = _CagwEncapErrorSignalingPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 18),
    _CagwEncapErrorSignalingPktsDrops_Type()
)
cagwEncapErrorSignalingPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwEncapErrorSignalingPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwEncapErrorSignalingPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwEncapErrorSignalingPktsDrops.setDescription("The number of signaling packets dropped due to encapsulation errors.")
_CagwDisposedSignalingPktsDrops_Type = Counter32
_CagwDisposedSignalingPktsDrops_Object = MibTableColumn
cagwDisposedSignalingPktsDrops = _CagwDisposedSignalingPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 19),
    _CagwDisposedSignalingPktsDrops_Type()
)
cagwDisposedSignalingPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDisposedSignalingPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwDisposedSignalingPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDisposedSignalingPktsDrops.setDescription("The number of signaling packets disposed by the ASN-GW.")
_CagwEncapErrorDataPktsDrops_Type = Counter32
_CagwEncapErrorDataPktsDrops_Object = MibTableColumn
cagwEncapErrorDataPktsDrops = _CagwEncapErrorDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 41),
    _CagwEncapErrorDataPktsDrops_Type()
)
cagwEncapErrorDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwEncapErrorDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwEncapErrorDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwEncapErrorDataPktsDrops.setDescription("The number of data packets dropped due to encapsulation errors.")
_CagwInvalidAddressDataPktsDrops_Type = Counter32
_CagwInvalidAddressDataPktsDrops_Object = MibTableColumn
cagwInvalidAddressDataPktsDrops = _CagwInvalidAddressDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 42),
    _CagwInvalidAddressDataPktsDrops_Type()
)
cagwInvalidAddressDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwInvalidAddressDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwInvalidAddressDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwInvalidAddressDataPktsDrops.setDescription("The number of data packets dropped due to IP address not ours.")
_CagwServiceDisabledDataPktsDrops_Type = Counter32
_CagwServiceDisabledDataPktsDrops_Object = MibTableColumn
cagwServiceDisabledDataPktsDrops = _CagwServiceDisabledDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 43),
    _CagwServiceDisabledDataPktsDrops_Type()
)
cagwServiceDisabledDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwServiceDisabledDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwServiceDisabledDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwServiceDisabledDataPktsDrops.setDescription("The number of data packets dropped due to service disabled.")
_CagwInvalidProtocolTypeDataPktsDrops_Type = Counter32
_CagwInvalidProtocolTypeDataPktsDrops_Object = MibTableColumn
cagwInvalidProtocolTypeDataPktsDrops = _CagwInvalidProtocolTypeDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 44),
    _CagwInvalidProtocolTypeDataPktsDrops_Type()
)
cagwInvalidProtocolTypeDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwInvalidProtocolTypeDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwInvalidProtocolTypeDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwInvalidProtocolTypeDataPktsDrops.setDescription("The number of data packets dropped due to invalid protocol type.")
_CagwLengthErrorDataPktsDrops_Type = Counter32
_CagwLengthErrorDataPktsDrops_Object = MibTableColumn
cagwLengthErrorDataPktsDrops = _CagwLengthErrorDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 45),
    _CagwLengthErrorDataPktsDrops_Type()
)
cagwLengthErrorDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwLengthErrorDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwLengthErrorDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwLengthErrorDataPktsDrops.setDescription("The number of data packets dropped due to IP packet length error.")
_CagwAbsentKeyDataPktsDrops_Type = Counter32
_CagwAbsentKeyDataPktsDrops_Object = MibTableColumn
cagwAbsentKeyDataPktsDrops = _CagwAbsentKeyDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 46),
    _CagwAbsentKeyDataPktsDrops_Type()
)
cagwAbsentKeyDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwAbsentKeyDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwAbsentKeyDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwAbsentKeyDataPktsDrops.setDescription("The number of data packets dropped due to GRE key error.")
_CagwFlowNotFoundDataPktsDrops_Type = Counter32
_CagwFlowNotFoundDataPktsDrops_Object = MibTableColumn
cagwFlowNotFoundDataPktsDrops = _CagwFlowNotFoundDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 47),
    _CagwFlowNotFoundDataPktsDrops_Type()
)
cagwFlowNotFoundDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwFlowNotFoundDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwFlowNotFoundDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwFlowNotFoundDataPktsDrops.setDescription("The number of data packets dropped due to flow not found error.")
_CagwFlowPathNotFoundDataPktsDrops_Type = Counter32
_CagwFlowPathNotFoundDataPktsDrops_Object = MibTableColumn
cagwFlowPathNotFoundDataPktsDrops = _CagwFlowPathNotFoundDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 48),
    _CagwFlowPathNotFoundDataPktsDrops_Type()
)
cagwFlowPathNotFoundDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwFlowPathNotFoundDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwFlowPathNotFoundDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwFlowPathNotFoundDataPktsDrops.setDescription("The number of data packets dropped due to flow path not found.")
_CagwFlowPathInvalidSourceDataPktsDrops_Type = Counter32
_CagwFlowPathInvalidSourceDataPktsDrops_Object = MibTableColumn
cagwFlowPathInvalidSourceDataPktsDrops = _CagwFlowPathInvalidSourceDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 49),
    _CagwFlowPathInvalidSourceDataPktsDrops_Type()
)
cagwFlowPathInvalidSourceDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwFlowPathInvalidSourceDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwFlowPathInvalidSourceDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwFlowPathInvalidSourceDataPktsDrops.setDescription("The number of data packets dropped due to invalid source path address in the GRE header.")
_CagwSessionNotFoundDataPktsDrops_Type = Counter32
_CagwSessionNotFoundDataPktsDrops_Object = MibTableColumn
cagwSessionNotFoundDataPktsDrops = _CagwSessionNotFoundDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 50),
    _CagwSessionNotFoundDataPktsDrops_Type()
)
cagwSessionNotFoundDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwSessionNotFoundDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwSessionNotFoundDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwSessionNotFoundDataPktsDrops.setDescription("The number of data packets dropped due to session not found for the GRE key.")
_CagwSubscriberNotFoundDataPktsDrops_Type = Counter32
_CagwSubscriberNotFoundDataPktsDrops_Object = MibTableColumn
cagwSubscriberNotFoundDataPktsDrops = _CagwSubscriberNotFoundDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 51),
    _CagwSubscriberNotFoundDataPktsDrops_Type()
)
cagwSubscriberNotFoundDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwSubscriberNotFoundDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwSubscriberNotFoundDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwSubscriberNotFoundDataPktsDrops.setDescription("The number of data packets dropped due to subscriber not found for the GRE key.")
_CagwChecksumErrorDataPktsDrops_Type = Counter32
_CagwChecksumErrorDataPktsDrops_Object = MibTableColumn
cagwChecksumErrorDataPktsDrops = _CagwChecksumErrorDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 52),
    _CagwChecksumErrorDataPktsDrops_Type()
)
cagwChecksumErrorDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwChecksumErrorDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwChecksumErrorDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwChecksumErrorDataPktsDrops.setDescription("The number of data packets dropped due to checksum error.")
_CagwIngressFilteringDataPktsDrops_Type = Counter32
_CagwIngressFilteringDataPktsDrops_Object = MibTableColumn
cagwIngressFilteringDataPktsDrops = _CagwIngressFilteringDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 53),
    _CagwIngressFilteringDataPktsDrops_Type()
)
cagwIngressFilteringDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIngressFilteringDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwIngressFilteringDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwIngressFilteringDataPktsDrops.setDescription("The number of data packets dropped due to subscriber invalid source IP address.")
_CagwSequenceNumberErrorDataPktsDrops_Type = Counter32
_CagwSequenceNumberErrorDataPktsDrops_Object = MibTableColumn
cagwSequenceNumberErrorDataPktsDrops = _CagwSequenceNumberErrorDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 54),
    _CagwSequenceNumberErrorDataPktsDrops_Type()
)
cagwSequenceNumberErrorDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwSequenceNumberErrorDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwSequenceNumberErrorDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwSequenceNumberErrorDataPktsDrops.setDescription("The number of data packets dropped due to sequence number error.")
_CagwFragmentedDataPktsDrops_Type = Counter32
_CagwFragmentedDataPktsDrops_Object = MibTableColumn
cagwFragmentedDataPktsDrops = _CagwFragmentedDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 55),
    _CagwFragmentedDataPktsDrops_Type()
)
cagwFragmentedDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwFragmentedDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwFragmentedDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwFragmentedDataPktsDrops.setDescription("The number of data packets dropped due to fragmented packet.")
_CagwFramedRouteInserted_Type = Counter32
_CagwFramedRouteInserted_Object = MibTableColumn
cagwFramedRouteInserted = _CagwFramedRouteInserted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 56),
    _CagwFramedRouteInserted_Type()
)
cagwFramedRouteInserted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwFramedRouteInserted.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwFramedRouteInserted.setUnits("routes")
if mibBuilder.loadTexts:
    cagwFramedRouteInserted.setDescription("The number of framed routes that were inserted.")
_CagwFramedRouteInsertFailed_Type = Counter32
_CagwFramedRouteInsertFailed_Object = MibTableColumn
cagwFramedRouteInsertFailed = _CagwFramedRouteInsertFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 57),
    _CagwFramedRouteInsertFailed_Type()
)
cagwFramedRouteInsertFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwFramedRouteInsertFailed.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwFramedRouteInsertFailed.setUnits("routes")
if mibBuilder.loadTexts:
    cagwFramedRouteInsertFailed.setDescription("The number of framed routes that failed to be inserted.")
_CagwFramedRouteDeleted_Type = Counter32
_CagwFramedRouteDeleted_Object = MibTableColumn
cagwFramedRouteDeleted = _CagwFramedRouteDeleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 58),
    _CagwFramedRouteDeleted_Type()
)
cagwFramedRouteDeleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwFramedRouteDeleted.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwFramedRouteDeleted.setUnits("routes")
if mibBuilder.loadTexts:
    cagwFramedRouteDeleted.setDescription("The number of framed routes that were deleted.")
_CagwServiceFlowProfileNotFound_Type = Counter32
_CagwServiceFlowProfileNotFound_Object = MibTableColumn
cagwServiceFlowProfileNotFound = _CagwServiceFlowProfileNotFound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 59),
    _CagwServiceFlowProfileNotFound_Type()
)
cagwServiceFlowProfileNotFound.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwServiceFlowProfileNotFound.setStatus("current")
if mibBuilder.loadTexts:
    cagwServiceFlowProfileNotFound.setUnits("service flow profiles")
if mibBuilder.loadTexts:
    cagwServiceFlowProfileNotFound.setDescription("The number of service flow creation errors due to service flow profile not configured.")
_CagwQosProfileNotFound_Type = Counter32
_CagwQosProfileNotFound_Object = MibTableColumn
cagwQosProfileNotFound = _CagwQosProfileNotFound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 60),
    _CagwQosProfileNotFound_Type()
)
cagwQosProfileNotFound.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwQosProfileNotFound.setStatus("current")
if mibBuilder.loadTexts:
    cagwQosProfileNotFound.setUnits("qos profiles")
if mibBuilder.loadTexts:
    cagwQosProfileNotFound.setDescription("The number of service flow creation errors due to service flow QoS profile not configured.")
_CagwClassifierProfileNotFound_Type = Counter32
_CagwClassifierProfileNotFound_Object = MibTableColumn
cagwClassifierProfileNotFound = _CagwClassifierProfileNotFound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 61),
    _CagwClassifierProfileNotFound_Type()
)
cagwClassifierProfileNotFound.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwClassifierProfileNotFound.setStatus("current")
if mibBuilder.loadTexts:
    cagwClassifierProfileNotFound.setUnits("classifier profiles")
if mibBuilder.loadTexts:
    cagwClassifierProfileNotFound.setDescription("The number of service flow creation errors due to service flow packet classifier profile not configured.")
_CagwReceivedDataPkts_Type = Counter64
_CagwReceivedDataPkts_Object = MibTableColumn
cagwReceivedDataPkts = _CagwReceivedDataPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 62),
    _CagwReceivedDataPkts_Type()
)
cagwReceivedDataPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwReceivedDataPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cagwReceivedDataPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cagwReceivedDataPkts.setDescription("The number of data packets received by the ASN-GW.")
_CagwReceivedDataBytes_Type = Counter64
_CagwReceivedDataBytes_Object = MibTableColumn
cagwReceivedDataBytes = _CagwReceivedDataBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 63),
    _CagwReceivedDataBytes_Type()
)
cagwReceivedDataBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwReceivedDataBytes.setStatus("deprecated")
if mibBuilder.loadTexts:
    cagwReceivedDataBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwReceivedDataBytes.setDescription("The number of data bytes received by the ASN-GW.")
_CagwSentDataPkts_Type = Counter64
_CagwSentDataPkts_Object = MibTableColumn
cagwSentDataPkts = _CagwSentDataPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 64),
    _CagwSentDataPkts_Type()
)
cagwSentDataPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwSentDataPkts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cagwSentDataPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cagwSentDataPkts.setDescription("The number of data packets sent by the ASN-GW.")
_CagwSentDataBytes_Type = Counter64
_CagwSentDataBytes_Object = MibTableColumn
cagwSentDataBytes = _CagwSentDataBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 65),
    _CagwSentDataBytes_Type()
)
cagwSentDataBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwSentDataBytes.setStatus("deprecated")
if mibBuilder.loadTexts:
    cagwSentDataBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwSentDataBytes.setDescription("The number of data bytes sent by the ASN-GW.")
_CagwRejectedSessions_Type = Counter32
_CagwRejectedSessions_Object = MibTableColumn
cagwRejectedSessions = _CagwRejectedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 66),
    _CagwRejectedSessions_Type()
)
cagwRejectedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwRejectedSessions.setStatus("current")
if mibBuilder.loadTexts:
    cagwRejectedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwRejectedSessions.setDescription("The number of sessions that were rejected due to exceeding the maximum number of allowed subscribers. See object cagwMaximumSubscribers.")
_CagwRejectedFlows_Type = Counter32
_CagwRejectedFlows_Object = MibTableColumn
cagwRejectedFlows = _CagwRejectedFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 67),
    _CagwRejectedFlows_Type()
)
cagwRejectedFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwRejectedFlows.setStatus("current")
if mibBuilder.loadTexts:
    cagwRejectedFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cagwRejectedFlows.setDescription("The number of flows that were rejected due to exceeding the maximum number of flows allowed per session. See object cagwMaximumFlowsPerSession.")
_CagwRejectedBaseStations_Type = Counter32
_CagwRejectedBaseStations_Object = MibTableColumn
cagwRejectedBaseStations = _CagwRejectedBaseStations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 68),
    _CagwRejectedBaseStations_Type()
)
cagwRejectedBaseStations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwRejectedBaseStations.setStatus("current")
if mibBuilder.loadTexts:
    cagwRejectedBaseStations.setUnits("paths")
if mibBuilder.loadTexts:
    cagwRejectedBaseStations.setDescription("The number of paths that were rejected due to exceeding the maximum number of base stations allowed to connect to this ASN-GW. See object cagwMaximumBaseStations.")
_CagwSessionsDeletedByAgw_Type = Counter32
_CagwSessionsDeletedByAgw_Object = MibTableColumn
cagwSessionsDeletedByAgw = _CagwSessionsDeletedByAgw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 69),
    _CagwSessionsDeletedByAgw_Type()
)
cagwSessionsDeletedByAgw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwSessionsDeletedByAgw.setStatus("current")
if mibBuilder.loadTexts:
    cagwSessionsDeletedByAgw.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwSessionsDeletedByAgw.setDescription("Number of sessions deleted by the ASN-GW.")
_CagwIpGreReceivedDataPkts_Type = Counter64
_CagwIpGreReceivedDataPkts_Object = MibTableColumn
cagwIpGreReceivedDataPkts = _CagwIpGreReceivedDataPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 70),
    _CagwIpGreReceivedDataPkts_Type()
)
cagwIpGreReceivedDataPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIpGreReceivedDataPkts.setStatus("current")
if mibBuilder.loadTexts:
    cagwIpGreReceivedDataPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cagwIpGreReceivedDataPkts.setDescription("The number of data packets received by the ASN-GW on IP convergence sublayer.")
_CagwIpGreReceivedDataBytes_Type = Counter64
_CagwIpGreReceivedDataBytes_Object = MibTableColumn
cagwIpGreReceivedDataBytes = _CagwIpGreReceivedDataBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 71),
    _CagwIpGreReceivedDataBytes_Type()
)
cagwIpGreReceivedDataBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIpGreReceivedDataBytes.setStatus("current")
if mibBuilder.loadTexts:
    cagwIpGreReceivedDataBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwIpGreReceivedDataBytes.setDescription("The number of data bytes received by the ASN-GW on IP convergence sublayer.")
_CagwIpGreSentDataPkts_Type = Counter64
_CagwIpGreSentDataPkts_Object = MibTableColumn
cagwIpGreSentDataPkts = _CagwIpGreSentDataPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 72),
    _CagwIpGreSentDataPkts_Type()
)
cagwIpGreSentDataPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIpGreSentDataPkts.setStatus("current")
if mibBuilder.loadTexts:
    cagwIpGreSentDataPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cagwIpGreSentDataPkts.setDescription("The number of data packets sent by the ASN-GW on IP convergence sublayer.")
_CagwIpGreSentDataBytes_Type = Counter64
_CagwIpGreSentDataBytes_Object = MibTableColumn
cagwIpGreSentDataBytes = _CagwIpGreSentDataBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 73),
    _CagwIpGreSentDataBytes_Type()
)
cagwIpGreSentDataBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIpGreSentDataBytes.setStatus("current")
if mibBuilder.loadTexts:
    cagwIpGreSentDataBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwIpGreSentDataBytes.setDescription("The number of data bytes sent by the ASN-GW on IP convergence sublayer.")
_CagwEthGreReceivedDataPkts_Type = Counter64
_CagwEthGreReceivedDataPkts_Object = MibTableColumn
cagwEthGreReceivedDataPkts = _CagwEthGreReceivedDataPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 74),
    _CagwEthGreReceivedDataPkts_Type()
)
cagwEthGreReceivedDataPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwEthGreReceivedDataPkts.setStatus("current")
if mibBuilder.loadTexts:
    cagwEthGreReceivedDataPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cagwEthGreReceivedDataPkts.setDescription("The number of data packets received by the ASN-GW on ethernet convergence sublayer.")
_CagwEthGreReceivedDataBytes_Type = Counter64
_CagwEthGreReceivedDataBytes_Object = MibTableColumn
cagwEthGreReceivedDataBytes = _CagwEthGreReceivedDataBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 75),
    _CagwEthGreReceivedDataBytes_Type()
)
cagwEthGreReceivedDataBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwEthGreReceivedDataBytes.setStatus("current")
if mibBuilder.loadTexts:
    cagwEthGreReceivedDataBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwEthGreReceivedDataBytes.setDescription("The number of data bytes received by the ASN-GW on ethernet convergence sublayer.")
_CagwEthGreSentDataPkts_Type = Counter64
_CagwEthGreSentDataPkts_Object = MibTableColumn
cagwEthGreSentDataPkts = _CagwEthGreSentDataPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 76),
    _CagwEthGreSentDataPkts_Type()
)
cagwEthGreSentDataPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwEthGreSentDataPkts.setStatus("current")
if mibBuilder.loadTexts:
    cagwEthGreSentDataPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cagwEthGreSentDataPkts.setDescription("The number of data packets sent by the ASN-GW on ethernet convergence sublayer.")
_CagwEthGreSentDataBytes_Type = Counter64
_CagwEthGreSentDataBytes_Object = MibTableColumn
cagwEthGreSentDataBytes = _CagwEthGreSentDataBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 77),
    _CagwEthGreSentDataBytes_Type()
)
cagwEthGreSentDataBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwEthGreSentDataBytes.setStatus("current")
if mibBuilder.loadTexts:
    cagwEthGreSentDataBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwEthGreSentDataBytes.setDescription("The number of data bytes sent by the ASN-GW on ethernet convergence sublayer.")
_CagwRejectedHosts_Type = Counter32
_CagwRejectedHosts_Object = MibTableColumn
cagwRejectedHosts = _CagwRejectedHosts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 78),
    _CagwRejectedHosts_Type()
)
cagwRejectedHosts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwRejectedHosts.setStatus("current")
if mibBuilder.loadTexts:
    cagwRejectedHosts.setUnits("hosts")
if mibBuilder.loadTexts:
    cagwRejectedHosts.setDescription("The number of hosts open requests rejected.")
_CagwAgedOutStaticHosts_Type = Counter32
_CagwAgedOutStaticHosts_Object = MibTableColumn
cagwAgedOutStaticHosts = _CagwAgedOutStaticHosts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 79),
    _CagwAgedOutStaticHosts_Type()
)
cagwAgedOutStaticHosts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwAgedOutStaticHosts.setStatus("current")
if mibBuilder.loadTexts:
    cagwAgedOutStaticHosts.setUnits("hosts")
if mibBuilder.loadTexts:
    cagwAgedOutStaticHosts.setDescription("The number of idle static hosts aged out.")
_CagwSuccessfulHandoff_Type = Counter32
_CagwSuccessfulHandoff_Object = MibTableColumn
cagwSuccessfulHandoff = _CagwSuccessfulHandoff_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 80),
    _CagwSuccessfulHandoff_Type()
)
cagwSuccessfulHandoff.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwSuccessfulHandoff.setStatus("current")
if mibBuilder.loadTexts:
    cagwSuccessfulHandoff.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwSuccessfulHandoff.setDescription("The number of successful session handoffs between Base Stations.")
_CagwFailedHandoff_Type = Counter32
_CagwFailedHandoff_Object = MibTableColumn
cagwFailedHandoff = _CagwFailedHandoff_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 81),
    _CagwFailedHandoff_Type()
)
cagwFailedHandoff.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwFailedHandoff.setStatus("current")
if mibBuilder.loadTexts:
    cagwFailedHandoff.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwFailedHandoff.setDescription("The number of failed session handoffs between base stations.")
_CagwSuccessfulCMACKeyUpdate_Type = Counter32
_CagwSuccessfulCMACKeyUpdate_Object = MibTableColumn
cagwSuccessfulCMACKeyUpdate = _CagwSuccessfulCMACKeyUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 82),
    _CagwSuccessfulCMACKeyUpdate_Type()
)
cagwSuccessfulCMACKeyUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwSuccessfulCMACKeyUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cagwSuccessfulCMACKeyUpdate.setUnits("CMACKeyUpdates")
if mibBuilder.loadTexts:
    cagwSuccessfulCMACKeyUpdate.setDescription("The number of successful CMAC Key count updates related to handoff between base stations.")
_CagwFailedCMACKeyUpdate_Type = Counter32
_CagwFailedCMACKeyUpdate_Object = MibTableColumn
cagwFailedCMACKeyUpdate = _CagwFailedCMACKeyUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 83),
    _CagwFailedCMACKeyUpdate_Type()
)
cagwFailedCMACKeyUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwFailedCMACKeyUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cagwFailedCMACKeyUpdate.setUnits("CMACKeyUpdates")
if mibBuilder.loadTexts:
    cagwFailedCMACKeyUpdate.setDescription("The number of failed CMAC Key count updates related to handoff between base stations.")
_CagwSuccessfulSecurityKeyExchange_Type = Counter32
_CagwSuccessfulSecurityKeyExchange_Object = MibTableColumn
cagwSuccessfulSecurityKeyExchange = _CagwSuccessfulSecurityKeyExchange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 84),
    _CagwSuccessfulSecurityKeyExchange_Type()
)
cagwSuccessfulSecurityKeyExchange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwSuccessfulSecurityKeyExchange.setStatus("current")
if mibBuilder.loadTexts:
    cagwSuccessfulSecurityKeyExchange.setUnits("SecurityKeyExchange")
if mibBuilder.loadTexts:
    cagwSuccessfulSecurityKeyExchange.setDescription("The number of successful Security Key exchange related to handoff between base stations.")
_CagwFailedSecurityKeyExchange_Type = Counter32
_CagwFailedSecurityKeyExchange_Object = MibTableColumn
cagwFailedSecurityKeyExchange = _CagwFailedSecurityKeyExchange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 85),
    _CagwFailedSecurityKeyExchange_Type()
)
cagwFailedSecurityKeyExchange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwFailedSecurityKeyExchange.setStatus("current")
if mibBuilder.loadTexts:
    cagwFailedSecurityKeyExchange.setUnits("SecurityKeyExchange")
if mibBuilder.loadTexts:
    cagwFailedSecurityKeyExchange.setDescription("The number of failed Security Key exchange related to handoff between base stations.")
_CagwIpGreReceivedRedirectedPkts_Type = Counter64
_CagwIpGreReceivedRedirectedPkts_Object = MibTableColumn
cagwIpGreReceivedRedirectedPkts = _CagwIpGreReceivedRedirectedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 86),
    _CagwIpGreReceivedRedirectedPkts_Type()
)
cagwIpGreReceivedRedirectedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIpGreReceivedRedirectedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cagwIpGreReceivedRedirectedPkts.setUnits("IpDataPktsRedirected")
if mibBuilder.loadTexts:
    cagwIpGreReceivedRedirectedPkts.setDescription("The number of data packets redirected on IP convergence sublayer")
_CagwIpGreReceivedRedirectedBytes_Type = Counter64
_CagwIpGreReceivedRedirectedBytes_Object = MibTableColumn
cagwIpGreReceivedRedirectedBytes = _CagwIpGreReceivedRedirectedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 87),
    _CagwIpGreReceivedRedirectedBytes_Type()
)
cagwIpGreReceivedRedirectedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIpGreReceivedRedirectedBytes.setStatus("current")
if mibBuilder.loadTexts:
    cagwIpGreReceivedRedirectedBytes.setUnits("IpDataBytesRedirected")
if mibBuilder.loadTexts:
    cagwIpGreReceivedRedirectedBytes.setDescription("The number of IP data Bytes redirected on IP convergence sublayer")
_CagwEthGreReceivedRedirectedPkts_Type = Counter64
_CagwEthGreReceivedRedirectedPkts_Object = MibTableColumn
cagwEthGreReceivedRedirectedPkts = _CagwEthGreReceivedRedirectedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 88),
    _CagwEthGreReceivedRedirectedPkts_Type()
)
cagwEthGreReceivedRedirectedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwEthGreReceivedRedirectedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cagwEthGreReceivedRedirectedPkts.setUnits("EthDataPktsRedirected")
if mibBuilder.loadTexts:
    cagwEthGreReceivedRedirectedPkts.setDescription("The number of data packets redirected on Ethernet convergence sublayer")
_CagwEthGreReceivedRedirectedBytes_Type = Counter64
_CagwEthGreReceivedRedirectedBytes_Object = MibTableColumn
cagwEthGreReceivedRedirectedBytes = _CagwEthGreReceivedRedirectedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 89),
    _CagwEthGreReceivedRedirectedBytes_Type()
)
cagwEthGreReceivedRedirectedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwEthGreReceivedRedirectedBytes.setStatus("current")
if mibBuilder.loadTexts:
    cagwEthGreReceivedRedirectedBytes.setUnits("EthDataBytesRedirected")
if mibBuilder.loadTexts:
    cagwEthGreReceivedRedirectedBytes.setDescription("The number of data Bytes redirected on Ethernet convergence sublayer")
_CagwThrottlingOfPuntsDataPktsDrops_Type = Counter32
_CagwThrottlingOfPuntsDataPktsDrops_Object = MibTableColumn
cagwThrottlingOfPuntsDataPktsDrops = _CagwThrottlingOfPuntsDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 90),
    _CagwThrottlingOfPuntsDataPktsDrops_Type()
)
cagwThrottlingOfPuntsDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwThrottlingOfPuntsDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwThrottlingOfPuntsDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwThrottlingOfPuntsDataPktsDrops.setDescription("The number of data packets dropped due to throttling of punts from cef path to process path")
_CagwLearningUpstreamDataPktsDrops_Type = Counter32
_CagwLearningUpstreamDataPktsDrops_Object = MibTableColumn
cagwLearningUpstreamDataPktsDrops = _CagwLearningUpstreamDataPktsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 91),
    _CagwLearningUpstreamDataPktsDrops_Type()
)
cagwLearningUpstreamDataPktsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwLearningUpstreamDataPktsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwLearningUpstreamDataPktsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwLearningUpstreamDataPktsDrops.setDescription("The number of data packets dropped due to gateway learning about static hosts from upstream data packets")
_CagwPuntedDataPkts_Type = Counter32
_CagwPuntedDataPkts_Object = MibTableColumn
cagwPuntedDataPkts = _CagwPuntedDataPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 92),
    _CagwPuntedDataPkts_Type()
)
cagwPuntedDataPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPuntedDataPkts.setStatus("current")
if mibBuilder.loadTexts:
    cagwPuntedDataPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPuntedDataPkts.setDescription("The number of data packets punted from cef path to process path")
_CagwRejectedSessionUnapprovedBs_Type = Counter32
_CagwRejectedSessionUnapprovedBs_Object = MibTableColumn
cagwRejectedSessionUnapprovedBs = _CagwRejectedSessionUnapprovedBs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 93),
    _CagwRejectedSessionUnapprovedBs_Type()
)
cagwRejectedSessionUnapprovedBs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwRejectedSessionUnapprovedBs.setStatus("current")
if mibBuilder.loadTexts:
    cagwRejectedSessionUnapprovedBs.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwRejectedSessionUnapprovedBs.setDescription("The number of session creation and/or session handoffs rejected because the requesting base station is not approved for it. List of approved base sations can be provisioned on AAA.")
_CagwPktsDroppedStaticIpHostNotAllowed_Type = Counter32
_CagwPktsDroppedStaticIpHostNotAllowed_Object = MibTableColumn
cagwPktsDroppedStaticIpHostNotAllowed = _CagwPktsDroppedStaticIpHostNotAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 94),
    _CagwPktsDroppedStaticIpHostNotAllowed_Type()
)
cagwPktsDroppedStaticIpHostNotAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPktsDroppedStaticIpHostNotAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cagwPktsDroppedStaticIpHostNotAllowed.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPktsDroppedStaticIpHostNotAllowed.setDescription("The number of packets for e.g. upstream ARP, upstream data packets, dropped due to failure in creation of Static IP Host. Static IP address not authorized by the AAA server.")
_CagwPktsDroppedMulticastBroadcast_Type = Counter32
_CagwPktsDroppedMulticastBroadcast_Object = MibTableColumn
cagwPktsDroppedMulticastBroadcast = _CagwPktsDroppedMulticastBroadcast_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 95),
    _CagwPktsDroppedMulticastBroadcast_Type()
)
cagwPktsDroppedMulticastBroadcast.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPktsDroppedMulticastBroadcast.setStatus("current")
if mibBuilder.loadTexts:
    cagwPktsDroppedMulticastBroadcast.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPktsDroppedMulticastBroadcast.setDescription("The number of L2 multicast and broadcast data packets other than ARP and DHCP dropped by gateway.")
_CagwSlaProfileNotFound_Type = Counter32
_CagwSlaProfileNotFound_Object = MibTableColumn
cagwSlaProfileNotFound = _CagwSlaProfileNotFound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 96),
    _CagwSlaProfileNotFound_Type()
)
cagwSlaProfileNotFound.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwSlaProfileNotFound.setStatus("current")
if mibBuilder.loadTexts:
    cagwSlaProfileNotFound.setUnits("SLA profile")
if mibBuilder.loadTexts:
    cagwSlaProfileNotFound.setDescription("The number of session creation failures due to configuration error in SLA (Service Level Agreement) profile on gateway.")
_CagwPktsDroppedMipIncomplete_Type = Counter32
_CagwPktsDroppedMipIncomplete_Object = MibTableColumn
cagwPktsDroppedMipIncomplete = _CagwPktsDroppedMipIncomplete_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 97),
    _CagwPktsDroppedMipIncomplete_Type()
)
cagwPktsDroppedMipIncomplete.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPktsDroppedMipIncomplete.setStatus("current")
if mibBuilder.loadTexts:
    cagwPktsDroppedMipIncomplete.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPktsDroppedMipIncomplete.setDescription("The number of packets from PMIP capable subscribers for e.g. upstream ARP, upstream data packets, upstream DHCP dropped by gateway because they are received during MIP registration.")
_CagwCreatedPmipEnabledSubs_Type = Counter32
_CagwCreatedPmipEnabledSubs_Object = MibTableColumn
cagwCreatedPmipEnabledSubs = _CagwCreatedPmipEnabledSubs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 98),
    _CagwCreatedPmipEnabledSubs_Type()
)
cagwCreatedPmipEnabledSubs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCreatedPmipEnabledSubs.setStatus("current")
if mibBuilder.loadTexts:
    cagwCreatedPmipEnabledSubs.setUnits("subscribers")
if mibBuilder.loadTexts:
    cagwCreatedPmipEnabledSubs.setDescription("The total number of PMIP enabled subscribers created on this ASN-GW.")
_CagwDeletedPmipEnabledSubs_Type = Counter32
_CagwDeletedPmipEnabledSubs_Object = MibTableColumn
cagwDeletedPmipEnabledSubs = _CagwDeletedPmipEnabledSubs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 99),
    _CagwDeletedPmipEnabledSubs_Type()
)
cagwDeletedPmipEnabledSubs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDeletedPmipEnabledSubs.setStatus("current")
if mibBuilder.loadTexts:
    cagwDeletedPmipEnabledSubs.setUnits("subscribers")
if mibBuilder.loadTexts:
    cagwDeletedPmipEnabledSubs.setDescription("The total number of PMIP enabled subscribers deleted on this ASN-GW.")
_CagwPktsDropPmipStaticIpHost_Type = Counter32
_CagwPktsDropPmipStaticIpHost_Object = MibTableColumn
cagwPktsDropPmipStaticIpHost = _CagwPktsDropPmipStaticIpHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 100),
    _CagwPktsDropPmipStaticIpHost_Type()
)
cagwPktsDropPmipStaticIpHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPktsDropPmipStaticIpHost.setStatus("current")
if mibBuilder.loadTexts:
    cagwPktsDropPmipStaticIpHost.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPktsDropPmipStaticIpHost.setDescription("The number of packets for e.g. upstream ARP, upstream data packets, dropped due to failure in creation of Static IP PMIP Host. Static IP address not authorized by the HA.")
_CagwIdleModeEntryMsBsInitiated_Type = Counter32
_CagwIdleModeEntryMsBsInitiated_Object = MibTableColumn
cagwIdleModeEntryMsBsInitiated = _CagwIdleModeEntryMsBsInitiated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 101),
    _CagwIdleModeEntryMsBsInitiated_Type()
)
cagwIdleModeEntryMsBsInitiated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeEntryMsBsInitiated.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeEntryMsBsInitiated.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModeEntryMsBsInitiated.setDescription("The number of MS or BS initated idlemode entry.")
_CagwIdleModeEntryBwgInitiated_Type = Counter32
_CagwIdleModeEntryBwgInitiated_Object = MibTableColumn
cagwIdleModeEntryBwgInitiated = _CagwIdleModeEntryBwgInitiated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 102),
    _CagwIdleModeEntryBwgInitiated_Type()
)
cagwIdleModeEntryBwgInitiated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeEntryBwgInitiated.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeEntryBwgInitiated.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModeEntryBwgInitiated.setDescription("The number of ASN-GW initated idlemode entry.")
_CagwIdleModeEntryFailures_Type = Counter32
_CagwIdleModeEntryFailures_Object = MibTableColumn
cagwIdleModeEntryFailures = _CagwIdleModeEntryFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 103),
    _CagwIdleModeEntryFailures_Type()
)
cagwIdleModeEntryFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeEntryFailures.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeEntryFailures.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModeEntryFailures.setDescription("The number of idlemode entry failures.")
_CagwIdleModeExitMsBsInitiated_Type = Counter32
_CagwIdleModeExitMsBsInitiated_Object = MibTableColumn
cagwIdleModeExitMsBsInitiated = _CagwIdleModeExitMsBsInitiated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 104),
    _CagwIdleModeExitMsBsInitiated_Type()
)
cagwIdleModeExitMsBsInitiated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeExitMsBsInitiated.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeExitMsBsInitiated.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModeExitMsBsInitiated.setDescription("The number of MS or BS initiated idlemode exit.")
_CagwIdleModeExitBwgInitiated_Type = Counter32
_CagwIdleModeExitBwgInitiated_Object = MibTableColumn
cagwIdleModeExitBwgInitiated = _CagwIdleModeExitBwgInitiated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 105),
    _CagwIdleModeExitBwgInitiated_Type()
)
cagwIdleModeExitBwgInitiated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeExitBwgInitiated.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeExitBwgInitiated.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModeExitBwgInitiated.setDescription("The number of ASN-GW initiated idlemode exit.")
_CagwIdleModeExitFailures_Type = Counter32
_CagwIdleModeExitFailures_Object = MibTableColumn
cagwIdleModeExitFailures = _CagwIdleModeExitFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 106),
    _CagwIdleModeExitFailures_Type()
)
cagwIdleModeExitFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeExitFailures.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeExitFailures.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModeExitFailures.setDescription("The number of idlemode exit failures.")
_CagwIdleModeLocUpdtPgidChange_Type = Counter32
_CagwIdleModeLocUpdtPgidChange_Object = MibTableColumn
cagwIdleModeLocUpdtPgidChange = _CagwIdleModeLocUpdtPgidChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 107),
    _CagwIdleModeLocUpdtPgidChange_Type()
)
cagwIdleModeLocUpdtPgidChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtPgidChange.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtPgidChange.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtPgidChange.setDescription("The number of idlemode location update messages received by gateway because of paging group ID change.")
_CagwIdleModeLocUpdtPowerDown_Type = Counter32
_CagwIdleModeLocUpdtPowerDown_Object = MibTableColumn
cagwIdleModeLocUpdtPowerDown = _CagwIdleModeLocUpdtPowerDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 108),
    _CagwIdleModeLocUpdtPowerDown_Type()
)
cagwIdleModeLocUpdtPowerDown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtPowerDown.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtPowerDown.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtPowerDown.setDescription("The number of idlemode location update messages received by gateway because of MS power down.")
_CagwIdleModeLocUpdtPeriodic_Type = Counter32
_CagwIdleModeLocUpdtPeriodic_Object = MibTableColumn
cagwIdleModeLocUpdtPeriodic = _CagwIdleModeLocUpdtPeriodic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 109),
    _CagwIdleModeLocUpdtPeriodic_Type()
)
cagwIdleModeLocUpdtPeriodic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtPeriodic.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtPeriodic.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtPeriodic.setDescription("The number of idlemode periodic location update messages received by gateway.")
_CagwIdleModeLocUpdtFailures_Type = Counter32
_CagwIdleModeLocUpdtFailures_Object = MibTableColumn
cagwIdleModeLocUpdtFailures = _CagwIdleModeLocUpdtFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 110),
    _CagwIdleModeLocUpdtFailures_Type()
)
cagwIdleModeLocUpdtFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtFailures.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtFailures.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModeLocUpdtFailures.setDescription("The number of idlemode location update failures.")
_CagwIdleModePageAttemptsDwnlnkData_Type = Counter32
_CagwIdleModePageAttemptsDwnlnkData_Object = MibTableColumn
cagwIdleModePageAttemptsDwnlnkData = _CagwIdleModePageAttemptsDwnlnkData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 111),
    _CagwIdleModePageAttemptsDwnlnkData_Type()
)
cagwIdleModePageAttemptsDwnlnkData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModePageAttemptsDwnlnkData.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModePageAttemptsDwnlnkData.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModePageAttemptsDwnlnkData.setDescription("The number of idlemode paging attempts for downlink data.")
_CagwIdleModePageFailuresDwnlnkData_Type = Counter32
_CagwIdleModePageFailuresDwnlnkData_Object = MibTableColumn
cagwIdleModePageFailuresDwnlnkData = _CagwIdleModePageFailuresDwnlnkData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 112),
    _CagwIdleModePageFailuresDwnlnkData_Type()
)
cagwIdleModePageFailuresDwnlnkData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModePageFailuresDwnlnkData.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModePageFailuresDwnlnkData.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModePageFailuresDwnlnkData.setDescription("The number of idlemode paging failures for downlink data.")
_CagwIdleModePageAttemptsLocUpdt_Type = Counter32
_CagwIdleModePageAttemptsLocUpdt_Object = MibTableColumn
cagwIdleModePageAttemptsLocUpdt = _CagwIdleModePageAttemptsLocUpdt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 113),
    _CagwIdleModePageAttemptsLocUpdt_Type()
)
cagwIdleModePageAttemptsLocUpdt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModePageAttemptsLocUpdt.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModePageAttemptsLocUpdt.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModePageAttemptsLocUpdt.setDescription("The number of idlemode paging attempts for location update.")
_CagwIdleModePageFailuresLocUpdt_Type = Counter32
_CagwIdleModePageFailuresLocUpdt_Object = MibTableColumn
cagwIdleModePageFailuresLocUpdt = _CagwIdleModePageFailuresLocUpdt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 114),
    _CagwIdleModePageFailuresLocUpdt_Type()
)
cagwIdleModePageFailuresLocUpdt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModePageFailuresLocUpdt.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModePageFailuresLocUpdt.setUnits("messages")
if mibBuilder.loadTexts:
    cagwIdleModePageFailuresLocUpdt.setDescription("The number of idlemode paging failures for location update.")
_CagwIdleModeDirectedPagingSuccess_Type = Counter32
_CagwIdleModeDirectedPagingSuccess_Object = MibTableColumn
cagwIdleModeDirectedPagingSuccess = _CagwIdleModeDirectedPagingSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 115),
    _CagwIdleModeDirectedPagingSuccess_Type()
)
cagwIdleModeDirectedPagingSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeDirectedPagingSuccess.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeDirectedPagingSuccess.setDescription("The number of idlemode directed paging success.")
_CagwIdleModeDirectedPagingRetries_Type = Counter32
_CagwIdleModeDirectedPagingRetries_Object = MibTableColumn
cagwIdleModeDirectedPagingRetries = _CagwIdleModeDirectedPagingRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 116),
    _CagwIdleModeDirectedPagingRetries_Type()
)
cagwIdleModeDirectedPagingRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeDirectedPagingRetries.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeDirectedPagingRetries.setDescription("The number of idlemode directed paging retries.")
_CagwIdleModeFloodPagingSuccess_Type = Counter32
_CagwIdleModeFloodPagingSuccess_Object = MibTableColumn
cagwIdleModeFloodPagingSuccess = _CagwIdleModeFloodPagingSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 117),
    _CagwIdleModeFloodPagingSuccess_Type()
)
cagwIdleModeFloodPagingSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeFloodPagingSuccess.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeFloodPagingSuccess.setDescription("The number of idlemode flood paging success.")
_CagwIdleModeFloodPagingRetries_Type = Counter32
_CagwIdleModeFloodPagingRetries_Object = MibTableColumn
cagwIdleModeFloodPagingRetries = _CagwIdleModeFloodPagingRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 118),
    _CagwIdleModeFloodPagingRetries_Type()
)
cagwIdleModeFloodPagingRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIdleModeFloodPagingRetries.setStatus("current")
if mibBuilder.loadTexts:
    cagwIdleModeFloodPagingRetries.setDescription("The number of idlemode flood paging retries.")
_CagwPodRequestsRecv_Type = Counter32
_CagwPodRequestsRecv_Object = MibTableColumn
cagwPodRequestsRecv = _CagwPodRequestsRecv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 119),
    _CagwPodRequestsRecv_Type()
)
cagwPodRequestsRecv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPodRequestsRecv.setStatus("current")
if mibBuilder.loadTexts:
    cagwPodRequestsRecv.setUnits("requests")
if mibBuilder.loadTexts:
    cagwPodRequestsRecv.setDescription("The number of Packet of Disconnect (POD) requests received by gateway")
_CagwPodSuccessNotifsSent_Type = Counter32
_CagwPodSuccessNotifsSent_Object = MibTableColumn
cagwPodSuccessNotifsSent = _CagwPodSuccessNotifsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 120),
    _CagwPodSuccessNotifsSent_Type()
)
cagwPodSuccessNotifsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPodSuccessNotifsSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwPodSuccessNotifsSent.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwPodSuccessNotifsSent.setDescription("The number of Packet of Disconnect (POD) success notifications sent by gateway.")
_CagwPodFailureNotifsSent_Type = Counter32
_CagwPodFailureNotifsSent_Object = MibTableColumn
cagwPodFailureNotifsSent = _CagwPodFailureNotifsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 121),
    _CagwPodFailureNotifsSent_Type()
)
cagwPodFailureNotifsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPodFailureNotifsSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwPodFailureNotifsSent.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwPodFailureNotifsSent.setDescription("The number of Packet of Disconnect (POD) failure notifications sent by gateway.")
_CagwCoaReqRecv_Type = Counter32
_CagwCoaReqRecv_Object = MibTableColumn
cagwCoaReqRecv = _CagwCoaReqRecv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 122),
    _CagwCoaReqRecv_Type()
)
cagwCoaReqRecv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCoaReqRecv.setStatus("current")
if mibBuilder.loadTexts:
    cagwCoaReqRecv.setUnits("requests")
if mibBuilder.loadTexts:
    cagwCoaReqRecv.setDescription("The number of Change of Authorization (COA) requests received by gateway.")
_CagwCoaSuccessNotifsSent_Type = Counter32
_CagwCoaSuccessNotifsSent_Object = MibTableColumn
cagwCoaSuccessNotifsSent = _CagwCoaSuccessNotifsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 123),
    _CagwCoaSuccessNotifsSent_Type()
)
cagwCoaSuccessNotifsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCoaSuccessNotifsSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwCoaSuccessNotifsSent.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwCoaSuccessNotifsSent.setDescription("The number of Change of Authorization (COA) success notifications sent by gateway.")
_CagwCoaFailureNotifsSent_Type = Counter32
_CagwCoaFailureNotifsSent_Object = MibTableColumn
cagwCoaFailureNotifsSent = _CagwCoaFailureNotifsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 124),
    _CagwCoaFailureNotifsSent_Type()
)
cagwCoaFailureNotifsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwCoaFailureNotifsSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwCoaFailureNotifsSent.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwCoaFailureNotifsSent.setDescription("The number of Change of Authorization (COA) failure notifications sent by gateway.")
_CagwHotlineUplinkPktDropAclDeny_Type = Counter32
_CagwHotlineUplinkPktDropAclDeny_Object = MibTableColumn
cagwHotlineUplinkPktDropAclDeny = _CagwHotlineUplinkPktDropAclDeny_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 125),
    _CagwHotlineUplinkPktDropAclDeny_Type()
)
cagwHotlineUplinkPktDropAclDeny.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwHotlineUplinkPktDropAclDeny.setStatus("current")
if mibBuilder.loadTexts:
    cagwHotlineUplinkPktDropAclDeny.setUnits("packets")
if mibBuilder.loadTexts:
    cagwHotlineUplinkPktDropAclDeny.setDescription("The number of uplink packets dropped due to hotlining ACL deny.")
_CagwHotlineDownlinkPktDropAclDeny_Type = Counter32
_CagwHotlineDownlinkPktDropAclDeny_Object = MibTableColumn
cagwHotlineDownlinkPktDropAclDeny = _CagwHotlineDownlinkPktDropAclDeny_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 126),
    _CagwHotlineDownlinkPktDropAclDeny_Type()
)
cagwHotlineDownlinkPktDropAclDeny.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwHotlineDownlinkPktDropAclDeny.setStatus("current")
if mibBuilder.loadTexts:
    cagwHotlineDownlinkPktDropAclDeny.setUnits("packets")
if mibBuilder.loadTexts:
    cagwHotlineDownlinkPktDropAclDeny.setDescription("The number of downlink packets dropped due to hotlining ACL deny.")
_CagwUplinkPktDropUsrgrpAclDeny_Type = Counter32
_CagwUplinkPktDropUsrgrpAclDeny_Object = MibTableColumn
cagwUplinkPktDropUsrgrpAclDeny = _CagwUplinkPktDropUsrgrpAclDeny_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 127),
    _CagwUplinkPktDropUsrgrpAclDeny_Type()
)
cagwUplinkPktDropUsrgrpAclDeny.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUplinkPktDropUsrgrpAclDeny.setStatus("current")
if mibBuilder.loadTexts:
    cagwUplinkPktDropUsrgrpAclDeny.setUnits("packets")
if mibBuilder.loadTexts:
    cagwUplinkPktDropUsrgrpAclDeny.setDescription("The number of uplink packets dropped due to user-group ACL deny.")
_CagwDownlinkPktDropUsrgrpAclDeny_Type = Counter32
_CagwDownlinkPktDropUsrgrpAclDeny_Object = MibTableColumn
cagwDownlinkPktDropUsrgrpAclDeny = _CagwDownlinkPktDropUsrgrpAclDeny_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 128),
    _CagwDownlinkPktDropUsrgrpAclDeny_Type()
)
cagwDownlinkPktDropUsrgrpAclDeny.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDownlinkPktDropUsrgrpAclDeny.setStatus("current")
if mibBuilder.loadTexts:
    cagwDownlinkPktDropUsrgrpAclDeny.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDownlinkPktDropUsrgrpAclDeny.setDescription("The number of downlink packets dropped due to user-group ACL deny.")
_CagwDownlinkPktDropPagingAclDeny_Type = Counter32
_CagwDownlinkPktDropPagingAclDeny_Object = MibTableColumn
cagwDownlinkPktDropPagingAclDeny = _CagwDownlinkPktDropPagingAclDeny_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 1, 1, 1, 129),
    _CagwDownlinkPktDropPagingAclDeny_Type()
)
cagwDownlinkPktDropPagingAclDeny.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDownlinkPktDropPagingAclDeny.setStatus("current")
if mibBuilder.loadTexts:
    cagwDownlinkPktDropPagingAclDeny.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDownlinkPktDropPagingAclDeny.setDescription("The number of downlink packets dropped due to paging ACL deny.")
_CagwDhcpStatistics_ObjectIdentity = ObjectIdentity
cagwDhcpStatistics = _CagwDhcpStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2)
)
_CagwDhcpStatisticsTable_Object = MibTable
cagwDhcpStatisticsTable = _CagwDhcpStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1)
)
if mibBuilder.loadTexts:
    cagwDhcpStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpStatisticsTable.setDescription("The DHCP Statistics Table contains Statistics about DHCP packets processed by the ASN-GW.")
_CagwDhcpStatisticsEntry_Object = MibTableRow
cagwDhcpStatisticsEntry = _CagwDhcpStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1)
)
cagwDhcpStatisticsEntry.setIndexNames(
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwInstanceIndex"),
)
if mibBuilder.loadTexts:
    cagwDhcpStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpStatisticsEntry.setDescription("ASN-GW DHCP statistics entry.")
_CagwDhcpDiscoverPackets_Type = Counter32
_CagwDhcpDiscoverPackets_Object = MibTableColumn
cagwDhcpDiscoverPackets = _CagwDhcpDiscoverPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 1),
    _CagwDhcpDiscoverPackets_Type()
)
cagwDhcpDiscoverPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpDiscoverPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpDiscoverPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpDiscoverPackets.setDescription("The number of DHCP Discover packets transmitted by the DHCP relay in the ASN-GW to the DHCP server.")
_CagwDhcpOfferPackets_Type = Counter32
_CagwDhcpOfferPackets_Object = MibTableColumn
cagwDhcpOfferPackets = _CagwDhcpOfferPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 2),
    _CagwDhcpOfferPackets_Type()
)
cagwDhcpOfferPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpOfferPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpOfferPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpOfferPackets.setDescription("The number of DHCP Offer packets received by the DHCP relay in the ASN-GW from the DHCP server.")
_CagwDhcpRequestPackets_Type = Counter32
_CagwDhcpRequestPackets_Object = MibTableColumn
cagwDhcpRequestPackets = _CagwDhcpRequestPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 3),
    _CagwDhcpRequestPackets_Type()
)
cagwDhcpRequestPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpRequestPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpRequestPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpRequestPackets.setDescription("The number of DHCP Request packets transmitted by the DHCP relay in the ASN-GW to the DHCP server.")
_CagwDhcpDeclinePackets_Type = Counter32
_CagwDhcpDeclinePackets_Object = MibTableColumn
cagwDhcpDeclinePackets = _CagwDhcpDeclinePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 4),
    _CagwDhcpDeclinePackets_Type()
)
cagwDhcpDeclinePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpDeclinePackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpDeclinePackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpDeclinePackets.setDescription("The number of DHCP Decline packets transmitted by the DHCP relay in the ASN-GW to the DHCP server.")
_CagwDhcpAckPackets_Type = Counter32
_CagwDhcpAckPackets_Object = MibTableColumn
cagwDhcpAckPackets = _CagwDhcpAckPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 5),
    _CagwDhcpAckPackets_Type()
)
cagwDhcpAckPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpAckPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpAckPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpAckPackets.setDescription("The number of DHCP Ack packets received by the DHCP relay in the ASN-GW from the DHCP server.")
_CagwDhcpNakPackets_Type = Counter32
_CagwDhcpNakPackets_Object = MibTableColumn
cagwDhcpNakPackets = _CagwDhcpNakPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 6),
    _CagwDhcpNakPackets_Type()
)
cagwDhcpNakPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpNakPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpNakPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpNakPackets.setDescription("The number of DHCP Nak packets received by the DHCP relay in the ASN-GW from the DHCP server.")
_CagwDhcpReleasePackets_Type = Counter32
_CagwDhcpReleasePackets_Object = MibTableColumn
cagwDhcpReleasePackets = _CagwDhcpReleasePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 7),
    _CagwDhcpReleasePackets_Type()
)
cagwDhcpReleasePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpReleasePackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpReleasePackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpReleasePackets.setDescription("The number of DHCP Release packets transmitted by the DHCP relay in the ASN-GW to the DHCP server.")
_CagwDhcpInformPackets_Type = Counter32
_CagwDhcpInformPackets_Object = MibTableColumn
cagwDhcpInformPackets = _CagwDhcpInformPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 8),
    _CagwDhcpInformPackets_Type()
)
cagwDhcpInformPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpInformPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpInformPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpInformPackets.setDescription("The number of DHCP Inform packets transmitted by the DHCP relay in the ASN-GW to the DHCP server.")
_CagwDhcpLeaseQueryPackets_Type = Counter32
_CagwDhcpLeaseQueryPackets_Object = MibTableColumn
cagwDhcpLeaseQueryPackets = _CagwDhcpLeaseQueryPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 9),
    _CagwDhcpLeaseQueryPackets_Type()
)
cagwDhcpLeaseQueryPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpLeaseQueryPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpLeaseQueryPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpLeaseQueryPackets.setDescription("The number of DHCP Lease Query packets transmitted by the DHCP relay in the ASN-GW to the DHCP server.")
_CagwDhcpUnknownPackets_Type = Counter32
_CagwDhcpUnknownPackets_Object = MibTableColumn
cagwDhcpUnknownPackets = _CagwDhcpUnknownPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 10),
    _CagwDhcpUnknownPackets_Type()
)
cagwDhcpUnknownPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpUnknownPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpUnknownPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpUnknownPackets.setDescription("The number of DHCP Unknown packets processed by the DHCP relay in the ASN-GW.")
_CagwDhcpProxyDiscoverPackets_Type = Counter32
_CagwDhcpProxyDiscoverPackets_Object = MibTableColumn
cagwDhcpProxyDiscoverPackets = _CagwDhcpProxyDiscoverPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 11),
    _CagwDhcpProxyDiscoverPackets_Type()
)
cagwDhcpProxyDiscoverPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpProxyDiscoverPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyDiscoverPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpProxyDiscoverPackets.setDescription("The number of DHCP Discover packets received by the DHCP proxy server in the ASN-GW from the DHCP client.")
_CagwDhcpProxyOfferPackets_Type = Counter32
_CagwDhcpProxyOfferPackets_Object = MibTableColumn
cagwDhcpProxyOfferPackets = _CagwDhcpProxyOfferPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 12),
    _CagwDhcpProxyOfferPackets_Type()
)
cagwDhcpProxyOfferPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpProxyOfferPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyOfferPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpProxyOfferPackets.setDescription("The number of DHCP Offer packets transmitted by the DHCP proxy server in the ASN-GW to the DHCP client.")
_CagwDhcpProxyRequestPackets_Type = Counter32
_CagwDhcpProxyRequestPackets_Object = MibTableColumn
cagwDhcpProxyRequestPackets = _CagwDhcpProxyRequestPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 13),
    _CagwDhcpProxyRequestPackets_Type()
)
cagwDhcpProxyRequestPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpProxyRequestPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyRequestPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpProxyRequestPackets.setDescription("The number of DHCP Request packets received by the DHCP proxy server in the ASN-GW from the DHCP client.")
_CagwDhcpProxyDeclinePackets_Type = Counter32
_CagwDhcpProxyDeclinePackets_Object = MibTableColumn
cagwDhcpProxyDeclinePackets = _CagwDhcpProxyDeclinePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 14),
    _CagwDhcpProxyDeclinePackets_Type()
)
cagwDhcpProxyDeclinePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpProxyDeclinePackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyDeclinePackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpProxyDeclinePackets.setDescription("The number of DHCP Decline packets received by the DHCP proxy server in the ASN-GW from the DHCP client.")
_CagwDhcpProxyAckPackets_Type = Counter32
_CagwDhcpProxyAckPackets_Object = MibTableColumn
cagwDhcpProxyAckPackets = _CagwDhcpProxyAckPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 15),
    _CagwDhcpProxyAckPackets_Type()
)
cagwDhcpProxyAckPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpProxyAckPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyAckPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpProxyAckPackets.setDescription("The number of DHCP Ack packets transmitted by the DHCP proxy server in the ASN-GW to the DHCP client.")
_CagwDhcpProxyNakPackets_Type = Counter32
_CagwDhcpProxyNakPackets_Object = MibTableColumn
cagwDhcpProxyNakPackets = _CagwDhcpProxyNakPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 16),
    _CagwDhcpProxyNakPackets_Type()
)
cagwDhcpProxyNakPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpProxyNakPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyNakPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpProxyNakPackets.setDescription("The number of DHCP Nak packets transmitted by the DHCP proxy server in the ASN-GW to the DHCP client.")
_CagwDhcpProxyReleasePackets_Type = Counter32
_CagwDhcpProxyReleasePackets_Object = MibTableColumn
cagwDhcpProxyReleasePackets = _CagwDhcpProxyReleasePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 17),
    _CagwDhcpProxyReleasePackets_Type()
)
cagwDhcpProxyReleasePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpProxyReleasePackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyReleasePackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpProxyReleasePackets.setDescription("The number of DHCP Release packets received by the DHCP proxy server in the ASN-GW from the DHCP client.")
_CagwDhcpProxyInformPackets_Type = Counter32
_CagwDhcpProxyInformPackets_Object = MibTableColumn
cagwDhcpProxyInformPackets = _CagwDhcpProxyInformPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 18),
    _CagwDhcpProxyInformPackets_Type()
)
cagwDhcpProxyInformPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpProxyInformPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyInformPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpProxyInformPackets.setDescription("The number of DHCP Inform packets received by the DHCP proxy server in the ASN-GW from the DHCP client.")
_CagwDhcpProxyLeaseQueryPackets_Type = Counter32
_CagwDhcpProxyLeaseQueryPackets_Object = MibTableColumn
cagwDhcpProxyLeaseQueryPackets = _CagwDhcpProxyLeaseQueryPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 19),
    _CagwDhcpProxyLeaseQueryPackets_Type()
)
cagwDhcpProxyLeaseQueryPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpProxyLeaseQueryPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyLeaseQueryPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpProxyLeaseQueryPackets.setDescription("The number of DHCP Lease Query packets received by the DHCP proxy server in the ASN-GW from the DHCP client.")
_CagwDhcpProxyUnknownPackets_Type = Counter32
_CagwDhcpProxyUnknownPackets_Object = MibTableColumn
cagwDhcpProxyUnknownPackets = _CagwDhcpProxyUnknownPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 2, 1, 1, 20),
    _CagwDhcpProxyUnknownPackets_Type()
)
cagwDhcpProxyUnknownPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwDhcpProxyUnknownPackets.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyUnknownPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cagwDhcpProxyUnknownPackets.setDescription("The number of DHCP Unknown packets processed by DHCP proxy server.")
_CagwMessageStatistics_ObjectIdentity = ObjectIdentity
cagwMessageStatistics = _CagwMessageStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 3)
)
_CagwMsgTable_Object = MibTable
cagwMsgTable = _CagwMsgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 3, 1)
)
if mibBuilder.loadTexts:
    cagwMsgTable.setStatus("current")
if mibBuilder.loadTexts:
    cagwMsgTable.setReference("See reference [1] section 5. Message and Parameter Definitions for a detailed description of the R6 messages.")
if mibBuilder.loadTexts:
    cagwMsgTable.setDescription("The Message Table contains Statistics about all message types in the R6 protocol.")
_CagwMsgEntry_Object = MibTableRow
cagwMsgEntry = _CagwMsgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 3, 1, 1)
)
cagwMsgEntry.setIndexNames(
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwInstanceIndex"),
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwMsgType"),
)
if mibBuilder.loadTexts:
    cagwMsgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cagwMsgEntry.setDescription("Message statistics entry.")


class _CagwMsgType_Type(Integer32):
    """Custom type cagwMsgType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              11,
              12,
              21,
              22,
              23,
              31,
              32,
              33,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              51,
              52,
              53,
              61,
              62,
              71,
              72,
              73,
              74,
              75,
              76,
              77)
        )
    )
    namedValues = NamedValues(
        *(("preAttachmentRequest", 1),
          ("preAttachmentResponse", 2),
          ("preAttachmentAck", 3),
          ("authRelayEapStart", 11),
          ("authRelayEapTransfer", 12),
          ("keyChangeDirective", 21),
          ("keyChangeConfirm", 22),
          ("keyChangeAck", 23),
          ("attachmentRequest", 31),
          ("attachmentResponse", 32),
          ("attachmentAck", 33),
          ("datapathRegRequest", 41),
          ("datapathRegResponse", 42),
          ("datapathRegAck", 43),
          ("datapathModifyRequest", 44),
          ("datapathModifyResponse", 45),
          ("datapathModifyAck", 46),
          ("datapathDeregRequest", 47),
          ("datapathDeregResponse", 48),
          ("datapathDeregAck", 49),
          ("contextDeliveryRequest", 51),
          ("contextDeliveryReport", 52),
          ("contextDeliveryAck", 53),
          ("keepaliveRequest", 61),
          ("keepaliveResponse", 62),
          ("handoffRegRequest", 71),
          ("handoffRegResponse", 72),
          ("handoffRegAck", 73),
          ("handoffDeregRequest", 74),
          ("handoffDeregResponse", 75),
          ("handoffDeregAck", 76),
          ("handoffSuccessful", 77))
    )


_CagwMsgType_Type.__name__ = "Integer32"
_CagwMsgType_Object = MibTableColumn
cagwMsgType = _CagwMsgType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 3, 1, 1, 1),
    _CagwMsgType_Type()
)
cagwMsgType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cagwMsgType.setStatus("current")
if mibBuilder.loadTexts:
    cagwMsgType.setDescription("The type of the messages.")
_CagwMsgSent_Type = Counter32
_CagwMsgSent_Object = MibTableColumn
cagwMsgSent = _CagwMsgSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 3, 1, 1, 2),
    _CagwMsgSent_Type()
)
cagwMsgSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwMsgSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwMsgSent.setUnits("messages")
if mibBuilder.loadTexts:
    cagwMsgSent.setDescription("Total number of messages Sent.")
_CagwMsgReceived_Type = Counter32
_CagwMsgReceived_Object = MibTableColumn
cagwMsgReceived = _CagwMsgReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 3, 1, 1, 3),
    _CagwMsgReceived_Type()
)
cagwMsgReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwMsgReceived.setStatus("current")
if mibBuilder.loadTexts:
    cagwMsgReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cagwMsgReceived.setDescription("Total number of messages Received.")
_CagwMsgResent_Type = Counter32
_CagwMsgResent_Object = MibTableColumn
cagwMsgResent = _CagwMsgResent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 3, 1, 1, 4),
    _CagwMsgResent_Type()
)
cagwMsgResent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwMsgResent.setStatus("current")
if mibBuilder.loadTexts:
    cagwMsgResent.setUnits("messages")
if mibBuilder.loadTexts:
    cagwMsgResent.setDescription("Total number of messages Resent.")
_CagwUserGrpStatistics_ObjectIdentity = ObjectIdentity
cagwUserGrpStatistics = _CagwUserGrpStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4)
)
_CagwUserGrpTable_Object = MibTable
cagwUserGrpTable = _CagwUserGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1)
)
if mibBuilder.loadTexts:
    cagwUserGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpTable.setDescription("The User Group table includes information and statistics about each user group.")
_CagwUserGrpEntry_Object = MibTableRow
cagwUserGrpEntry = _CagwUserGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1)
)
cagwUserGrpEntry.setIndexNames(
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwInstanceIndex"),
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwUserGrpDomainName"),
)
if mibBuilder.loadTexts:
    cagwUserGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpEntry.setDescription("User Group Information.")


class _CagwUserGrpDomainName_Type(SnmpAdminString):
    """Custom type cagwUserGrpDomainName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CagwUserGrpDomainName_Type.__name__ = "SnmpAdminString"
_CagwUserGrpDomainName_Object = MibTableColumn
cagwUserGrpDomainName = _CagwUserGrpDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 1),
    _CagwUserGrpDomainName_Type()
)
cagwUserGrpDomainName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cagwUserGrpDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpDomainName.setDescription("Domain Name identifying a User Group.")


class _CagwUserGrpServiceMode_Type(Integer32):
    """Custom type cagwUserGrpServiceMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("operational", 0),
          ("disable", 1),
          ("maintenance", 2))
    )


_CagwUserGrpServiceMode_Type.__name__ = "Integer32"
_CagwUserGrpServiceMode_Object = MibTableColumn
cagwUserGrpServiceMode = _CagwUserGrpServiceMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 2),
    _CagwUserGrpServiceMode_Type()
)
cagwUserGrpServiceMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpServiceMode.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpServiceMode.setDescription("The User Group service mode.")
_CagwUserGrpCreatedSessions_Type = Counter32
_CagwUserGrpCreatedSessions_Object = MibTableColumn
cagwUserGrpCreatedSessions = _CagwUserGrpCreatedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 3),
    _CagwUserGrpCreatedSessions_Type()
)
cagwUserGrpCreatedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpCreatedSessions.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpCreatedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwUserGrpCreatedSessions.setDescription("Total number of sessions created per user group.")
_CagwUserGrpDeletedSessions_Type = Counter32
_CagwUserGrpDeletedSessions_Object = MibTableColumn
cagwUserGrpDeletedSessions = _CagwUserGrpDeletedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 4),
    _CagwUserGrpDeletedSessions_Type()
)
cagwUserGrpDeletedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpDeletedSessions.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpDeletedSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwUserGrpDeletedSessions.setDescription("Total number of sessions deleted per user group.")
_CagwUserGrpCurrentSessions_Type = Gauge32
_CagwUserGrpCurrentSessions_Object = MibTableColumn
cagwUserGrpCurrentSessions = _CagwUserGrpCurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 5),
    _CagwUserGrpCurrentSessions_Type()
)
cagwUserGrpCurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpCurrentSessions.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpCurrentSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwUserGrpCurrentSessions.setDescription("Total number of active sessions per user group.")
_CagwUserGrpCreatedFlows_Type = Counter32
_CagwUserGrpCreatedFlows_Object = MibTableColumn
cagwUserGrpCreatedFlows = _CagwUserGrpCreatedFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 6),
    _CagwUserGrpCreatedFlows_Type()
)
cagwUserGrpCreatedFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpCreatedFlows.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpCreatedFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cagwUserGrpCreatedFlows.setDescription("Total number of flows created per user group.")
_CagwUserGrpDeletedFlows_Type = Counter32
_CagwUserGrpDeletedFlows_Object = MibTableColumn
cagwUserGrpDeletedFlows = _CagwUserGrpDeletedFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 7),
    _CagwUserGrpDeletedFlows_Type()
)
cagwUserGrpDeletedFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpDeletedFlows.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpDeletedFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cagwUserGrpDeletedFlows.setDescription("Total number of flows deleted per user group.")
_CagwUserGrpCurrentFlows_Type = Gauge32
_CagwUserGrpCurrentFlows_Object = MibTableColumn
cagwUserGrpCurrentFlows = _CagwUserGrpCurrentFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 8),
    _CagwUserGrpCurrentFlows_Type()
)
cagwUserGrpCurrentFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpCurrentFlows.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpCurrentFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cagwUserGrpCurrentFlows.setDescription("Total number of active flows per user group.")
_CagwUserGrpPacketsSent_Type = Counter32
_CagwUserGrpPacketsSent_Object = MibTableColumn
cagwUserGrpPacketsSent = _CagwUserGrpPacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 9),
    _CagwUserGrpPacketsSent_Type()
)
cagwUserGrpPacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpPacketsSent.setStatus("deprecated")
if mibBuilder.loadTexts:
    cagwUserGrpPacketsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cagwUserGrpPacketsSent.setDescription("Total number of packets sent by this user group.")
_CagwUserGrpBytesSent_Type = Counter64
_CagwUserGrpBytesSent_Object = MibTableColumn
cagwUserGrpBytesSent = _CagwUserGrpBytesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 10),
    _CagwUserGrpBytesSent_Type()
)
cagwUserGrpBytesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpBytesSent.setStatus("deprecated")
if mibBuilder.loadTexts:
    cagwUserGrpBytesSent.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwUserGrpBytesSent.setDescription("Total number of bytes sent by this user group.")
_CagwUserGrpPacketsReceived_Type = Counter32
_CagwUserGrpPacketsReceived_Object = MibTableColumn
cagwUserGrpPacketsReceived = _CagwUserGrpPacketsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 11),
    _CagwUserGrpPacketsReceived_Type()
)
cagwUserGrpPacketsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpPacketsReceived.setStatus("deprecated")
if mibBuilder.loadTexts:
    cagwUserGrpPacketsReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cagwUserGrpPacketsReceived.setDescription("Total number of packets received by this user group.")
_CagwUserGrpBytesReceived_Type = Counter64
_CagwUserGrpBytesReceived_Object = MibTableColumn
cagwUserGrpBytesReceived = _CagwUserGrpBytesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 12),
    _CagwUserGrpBytesReceived_Type()
)
cagwUserGrpBytesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpBytesReceived.setStatus("deprecated")
if mibBuilder.loadTexts:
    cagwUserGrpBytesReceived.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwUserGrpBytesReceived.setDescription("Total number of bytes received by this user group.")
_CagwUserGrpInvalidSourcePacketsDrops_Type = Counter32
_CagwUserGrpInvalidSourcePacketsDrops_Object = MibTableColumn
cagwUserGrpInvalidSourcePacketsDrops = _CagwUserGrpInvalidSourcePacketsDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 13),
    _CagwUserGrpInvalidSourcePacketsDrops_Type()
)
cagwUserGrpInvalidSourcePacketsDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpInvalidSourcePacketsDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpInvalidSourcePacketsDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cagwUserGrpInvalidSourcePacketsDrops.setDescription("Number of packets dropped due to invalid source address.")
_CagwUserGrpInvalidSourceBytesDrops_Type = Counter32
_CagwUserGrpInvalidSourceBytesDrops_Object = MibTableColumn
cagwUserGrpInvalidSourceBytesDrops = _CagwUserGrpInvalidSourceBytesDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 14),
    _CagwUserGrpInvalidSourceBytesDrops_Type()
)
cagwUserGrpInvalidSourceBytesDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpInvalidSourceBytesDrops.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpInvalidSourceBytesDrops.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwUserGrpInvalidSourceBytesDrops.setDescription("Number of bytes dropped due to invalid source address.")
_CagwUserGrpIpGrePacketsSent_Type = Counter32
_CagwUserGrpIpGrePacketsSent_Object = MibTableColumn
cagwUserGrpIpGrePacketsSent = _CagwUserGrpIpGrePacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 15),
    _CagwUserGrpIpGrePacketsSent_Type()
)
cagwUserGrpIpGrePacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpIpGrePacketsSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpIpGrePacketsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cagwUserGrpIpGrePacketsSent.setDescription("Total number of packets sent by this user group on IP convergence sublayer.")
_CagwUserGrpIpGreBytesSent_Type = Counter64
_CagwUserGrpIpGreBytesSent_Object = MibTableColumn
cagwUserGrpIpGreBytesSent = _CagwUserGrpIpGreBytesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 16),
    _CagwUserGrpIpGreBytesSent_Type()
)
cagwUserGrpIpGreBytesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpIpGreBytesSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpIpGreBytesSent.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwUserGrpIpGreBytesSent.setDescription("Total number of bytes sent by this user group on IP convergence sublayer.")
_CagwUserGrpIpGrePacketsReceived_Type = Counter32
_CagwUserGrpIpGrePacketsReceived_Object = MibTableColumn
cagwUserGrpIpGrePacketsReceived = _CagwUserGrpIpGrePacketsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 17),
    _CagwUserGrpIpGrePacketsReceived_Type()
)
cagwUserGrpIpGrePacketsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpIpGrePacketsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpIpGrePacketsReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cagwUserGrpIpGrePacketsReceived.setDescription("Total number of packets received by this user group on IP convergence sublayer.")
_CagwUserGrpIpGreBytesReceived_Type = Counter64
_CagwUserGrpIpGreBytesReceived_Object = MibTableColumn
cagwUserGrpIpGreBytesReceived = _CagwUserGrpIpGreBytesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 18),
    _CagwUserGrpIpGreBytesReceived_Type()
)
cagwUserGrpIpGreBytesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpIpGreBytesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpIpGreBytesReceived.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwUserGrpIpGreBytesReceived.setDescription("Total number of bytes received by this user group on IP convergence sublayer.")
_CagwUserGrpEthGrePacketsSent_Type = Counter32
_CagwUserGrpEthGrePacketsSent_Object = MibTableColumn
cagwUserGrpEthGrePacketsSent = _CagwUserGrpEthGrePacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 19),
    _CagwUserGrpEthGrePacketsSent_Type()
)
cagwUserGrpEthGrePacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpEthGrePacketsSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpEthGrePacketsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cagwUserGrpEthGrePacketsSent.setDescription("Total number of packets sent by this user group on ethernet convergence sublayer.")
_CagwUserGrpEthGreBytesSent_Type = Counter64
_CagwUserGrpEthGreBytesSent_Object = MibTableColumn
cagwUserGrpEthGreBytesSent = _CagwUserGrpEthGreBytesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 20),
    _CagwUserGrpEthGreBytesSent_Type()
)
cagwUserGrpEthGreBytesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpEthGreBytesSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpEthGreBytesSent.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwUserGrpEthGreBytesSent.setDescription("Total number of bytes sent by this user group on ethernet convergence sublayer.")
_CagwUserGrpEthGrePacketsReceived_Type = Counter32
_CagwUserGrpEthGrePacketsReceived_Object = MibTableColumn
cagwUserGrpEthGrePacketsReceived = _CagwUserGrpEthGrePacketsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 21),
    _CagwUserGrpEthGrePacketsReceived_Type()
)
cagwUserGrpEthGrePacketsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpEthGrePacketsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpEthGrePacketsReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cagwUserGrpEthGrePacketsReceived.setDescription("Total number of packets received by this user group on ethernet convergence sublayer.")
_CagwUserGrpEthGreBytesReceived_Type = Counter64
_CagwUserGrpEthGreBytesReceived_Object = MibTableColumn
cagwUserGrpEthGreBytesReceived = _CagwUserGrpEthGreBytesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 22),
    _CagwUserGrpEthGreBytesReceived_Type()
)
cagwUserGrpEthGreBytesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpEthGreBytesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpEthGreBytesReceived.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwUserGrpEthGreBytesReceived.setDescription("Total number of bytes received by this user group on ethernet convergence sublayer.")
_CagwUserGrpOverwritten_Type = Counter32
_CagwUserGrpOverwritten_Object = MibTableColumn
cagwUserGrpOverwritten = _CagwUserGrpOverwritten_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 23),
    _CagwUserGrpOverwritten_Type()
)
cagwUserGrpOverwritten.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpOverwritten.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpOverwritten.setUnits("number")
if mibBuilder.loadTexts:
    cagwUserGrpOverwritten.setDescription("Total number of times this user group got overwritten by user group received from AAA server. Users can belong to a particular user group at the time of initial entry and AAA can recategorize the user under different user group after successful authentication.")
_CagwUserGrpPodReqRecv_Type = Counter32
_CagwUserGrpPodReqRecv_Object = MibTableColumn
cagwUserGrpPodReqRecv = _CagwUserGrpPodReqRecv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 24),
    _CagwUserGrpPodReqRecv_Type()
)
cagwUserGrpPodReqRecv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpPodReqRecv.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpPodReqRecv.setUnits("requests")
if mibBuilder.loadTexts:
    cagwUserGrpPodReqRecv.setDescription("The number of Packet of Disconnect (POD) requests received by this user group")
_CagwUserGrpPodSuccessNotifsSent_Type = Counter32
_CagwUserGrpPodSuccessNotifsSent_Object = MibTableColumn
cagwUserGrpPodSuccessNotifsSent = _CagwUserGrpPodSuccessNotifsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 25),
    _CagwUserGrpPodSuccessNotifsSent_Type()
)
cagwUserGrpPodSuccessNotifsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpPodSuccessNotifsSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpPodSuccessNotifsSent.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwUserGrpPodSuccessNotifsSent.setDescription("The number of Packet of Disconnect (POD) success notifications sent by this user group.")
_CagwUserGrpPodFailureNotifsSent_Type = Counter32
_CagwUserGrpPodFailureNotifsSent_Object = MibTableColumn
cagwUserGrpPodFailureNotifsSent = _CagwUserGrpPodFailureNotifsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 26),
    _CagwUserGrpPodFailureNotifsSent_Type()
)
cagwUserGrpPodFailureNotifsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpPodFailureNotifsSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpPodFailureNotifsSent.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwUserGrpPodFailureNotifsSent.setDescription("The number of Packet of Disconnect (POD) failure notifications sent by this user group.")
_CagwUserGrpCoaReqRecv_Type = Counter32
_CagwUserGrpCoaReqRecv_Object = MibTableColumn
cagwUserGrpCoaReqRecv = _CagwUserGrpCoaReqRecv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 27),
    _CagwUserGrpCoaReqRecv_Type()
)
cagwUserGrpCoaReqRecv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpCoaReqRecv.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpCoaReqRecv.setUnits("requests")
if mibBuilder.loadTexts:
    cagwUserGrpCoaReqRecv.setDescription("The number of Change of Authorization (COA) requests received by this user group.")
_CagwUserGrpCoaSuccessNotifsSent_Type = Counter32
_CagwUserGrpCoaSuccessNotifsSent_Object = MibTableColumn
cagwUserGrpCoaSuccessNotifsSent = _CagwUserGrpCoaSuccessNotifsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 28),
    _CagwUserGrpCoaSuccessNotifsSent_Type()
)
cagwUserGrpCoaSuccessNotifsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpCoaSuccessNotifsSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpCoaSuccessNotifsSent.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwUserGrpCoaSuccessNotifsSent.setDescription("The number of Change of Authorization (COA) success notifications sent by this user group.")
_CagwUserGrpCoaFailureNotifsSent_Type = Counter32
_CagwUserGrpCoaFailureNotifsSent_Object = MibTableColumn
cagwUserGrpCoaFailureNotifsSent = _CagwUserGrpCoaFailureNotifsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 29),
    _CagwUserGrpCoaFailureNotifsSent_Type()
)
cagwUserGrpCoaFailureNotifsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpCoaFailureNotifsSent.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpCoaFailureNotifsSent.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwUserGrpCoaFailureNotifsSent.setDescription("The number of Change of Authorization (COA) failure notifications sent by this user group.")
_CagwUserGrpRejSession_Type = Counter32
_CagwUserGrpRejSession_Object = MibTableColumn
cagwUserGrpRejSession = _CagwUserGrpRejSession_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 4, 1, 1, 30),
    _CagwUserGrpRejSession_Type()
)
cagwUserGrpRejSession.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwUserGrpRejSession.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpRejSession.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwUserGrpRejSession.setDescription("The number of session rejected due to service mode not operational.")
_CagwPathStatistics_ObjectIdentity = ObjectIdentity
cagwPathStatistics = _CagwPathStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5)
)
_CagwPathTable_Object = MibTable
cagwPathTable = _CagwPathTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1)
)
if mibBuilder.loadTexts:
    cagwPathTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathTable.setDescription("The Path table includes information and statistics about each base station.")
_CagwPathEntry_Object = MibTableRow
cagwPathEntry = _CagwPathEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1)
)
cagwPathEntry.setIndexNames(
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwInstanceIndex"),
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwPathRemoteIpType"),
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwPathRemoteIp"),
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwPathType"),
)
if mibBuilder.loadTexts:
    cagwPathEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathEntry.setDescription("Path Information.")
_CagwPathRemoteIpType_Type = InetAddressType
_CagwPathRemoteIpType_Object = MibTableColumn
cagwPathRemoteIpType = _CagwPathRemoteIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 1),
    _CagwPathRemoteIpType_Type()
)
cagwPathRemoteIpType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cagwPathRemoteIpType.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathRemoteIpType.setDescription("Path IP Address type at the base station side.")


class _CagwPathRemoteIp_Type(InetAddress):
    """Custom type cagwPathRemoteIp based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 20),
    )


_CagwPathRemoteIp_Type.__name__ = "InetAddress"
_CagwPathRemoteIp_Object = MibTableColumn
cagwPathRemoteIp = _CagwPathRemoteIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 2),
    _CagwPathRemoteIp_Type()
)
cagwPathRemoteIp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cagwPathRemoteIp.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathRemoteIp.setDescription("Path IP Address at the base station side.")


class _CagwPathType_Type(Integer32):
    """Custom type cagwPathType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("signaling", 1),
          ("data", 2))
    )


_CagwPathType_Type.__name__ = "Integer32"
_CagwPathType_Object = MibTableColumn
cagwPathType = _CagwPathType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 3),
    _CagwPathType_Type()
)
cagwPathType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cagwPathType.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathType.setDescription("Path Type: Signaling or Data.")
_CagwPathLocalIpType_Type = InetAddressType
_CagwPathLocalIpType_Object = MibTableColumn
cagwPathLocalIpType = _CagwPathLocalIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 4),
    _CagwPathLocalIpType_Type()
)
cagwPathLocalIpType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathLocalIpType.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathLocalIpType.setDescription("Path IP Address type at the ASN-GW side.")
_CagwPathLocalIp_Type = InetAddress
_CagwPathLocalIp_Object = MibTableColumn
cagwPathLocalIp = _CagwPathLocalIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 5),
    _CagwPathLocalIp_Type()
)
cagwPathLocalIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathLocalIp.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathLocalIp.setDescription("Path IP Address at the ASN-GW side.")
_CagwPathCurrentSessions_Type = Gauge32
_CagwPathCurrentSessions_Object = MibTableColumn
cagwPathCurrentSessions = _CagwPathCurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 6),
    _CagwPathCurrentSessions_Type()
)
cagwPathCurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathCurrentSessions.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathCurrentSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwPathCurrentSessions.setDescription("Number of Sessions over the path.")
_CagwPathCurrentFlows_Type = Gauge32
_CagwPathCurrentFlows_Object = MibTableColumn
cagwPathCurrentFlows = _CagwPathCurrentFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 7),
    _CagwPathCurrentFlows_Type()
)
cagwPathCurrentFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathCurrentFlows.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathCurrentFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cagwPathCurrentFlows.setDescription("Number of Flows over the path.")
_CagwPathPacketsSent_Type = Counter32
_CagwPathPacketsSent_Object = MibTableColumn
cagwPathPacketsSent = _CagwPathPacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 8),
    _CagwPathPacketsSent_Type()
)
cagwPathPacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathPacketsSent.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathPacketsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPathPacketsSent.setDescription("Total Number of packets sent over the path.")
_CagwPathBytesSent_Type = Counter64
_CagwPathBytesSent_Object = MibTableColumn
cagwPathBytesSent = _CagwPathBytesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 9),
    _CagwPathBytesSent_Type()
)
cagwPathBytesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathBytesSent.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathBytesSent.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwPathBytesSent.setDescription("Total Number of bytes sent over the path.")
_CagwPathPacketsReceived_Type = Counter32
_CagwPathPacketsReceived_Object = MibTableColumn
cagwPathPacketsReceived = _CagwPathPacketsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 10),
    _CagwPathPacketsReceived_Type()
)
cagwPathPacketsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathPacketsReceived.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathPacketsReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPathPacketsReceived.setDescription("Total Number of packets received over the path.")
_CagwPathBytesReceived_Type = Counter64
_CagwPathBytesReceived_Object = MibTableColumn
cagwPathBytesReceived = _CagwPathBytesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 1, 1, 11),
    _CagwPathBytesReceived_Type()
)
cagwPathBytesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathBytesReceived.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathBytesReceived.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwPathBytesReceived.setDescription("Total Number of bytes received over the path.")
_CagwPathRev1Table_Object = MibTable
cagwPathRev1Table = _CagwPathRev1Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2)
)
if mibBuilder.loadTexts:
    cagwPathRev1Table.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathRev1Table.setDescription("The Path table includes information and statistics about each base station.")
_CagwPathRev1Entry_Object = MibTableRow
cagwPathRev1Entry = _CagwPathRev1Entry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1)
)
cagwPathRev1Entry.setIndexNames(
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwInstanceIndex"),
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwPathTypeRev1"),
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwPathRemoteIpTypeRev1"),
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwPathRemoteIpRev1"),
)
if mibBuilder.loadTexts:
    cagwPathRev1Entry.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathRev1Entry.setDescription("Path Information.")


class _CagwPathTypeRev1_Type(Integer32):
    """Custom type cagwPathTypeRev1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("signaling", 1),
          ("data", 2))
    )


_CagwPathTypeRev1_Type.__name__ = "Integer32"
_CagwPathTypeRev1_Object = MibTableColumn
cagwPathTypeRev1 = _CagwPathTypeRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 1),
    _CagwPathTypeRev1_Type()
)
cagwPathTypeRev1.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cagwPathTypeRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathTypeRev1.setDescription("Path Type: Signaling or Data.")
_CagwPathRemoteIpTypeRev1_Type = InetAddressType
_CagwPathRemoteIpTypeRev1_Object = MibTableColumn
cagwPathRemoteIpTypeRev1 = _CagwPathRemoteIpTypeRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 2),
    _CagwPathRemoteIpTypeRev1_Type()
)
cagwPathRemoteIpTypeRev1.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cagwPathRemoteIpTypeRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathRemoteIpTypeRev1.setDescription("Path IP Address type at the base station side.")


class _CagwPathRemoteIpRev1_Type(InetAddress):
    """Custom type cagwPathRemoteIpRev1 based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 20),
    )


_CagwPathRemoteIpRev1_Type.__name__ = "InetAddress"
_CagwPathRemoteIpRev1_Object = MibTableColumn
cagwPathRemoteIpRev1 = _CagwPathRemoteIpRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 3),
    _CagwPathRemoteIpRev1_Type()
)
cagwPathRemoteIpRev1.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cagwPathRemoteIpRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathRemoteIpRev1.setDescription("Path IP Address at the base station side.")
_CagwPathLocalIpTypeRev1_Type = InetAddressType
_CagwPathLocalIpTypeRev1_Object = MibTableColumn
cagwPathLocalIpTypeRev1 = _CagwPathLocalIpTypeRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 4),
    _CagwPathLocalIpTypeRev1_Type()
)
cagwPathLocalIpTypeRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathLocalIpTypeRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathLocalIpTypeRev1.setDescription("Path IP Address type at the ASN-GW side.")
_CagwPathLocalIpRev1_Type = InetAddress
_CagwPathLocalIpRev1_Object = MibTableColumn
cagwPathLocalIpRev1 = _CagwPathLocalIpRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 5),
    _CagwPathLocalIpRev1_Type()
)
cagwPathLocalIpRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathLocalIpRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathLocalIpRev1.setDescription("Path IP Address at the ASN-GW side.")
_CagwPathCurrentSessionsRev1_Type = Gauge32
_CagwPathCurrentSessionsRev1_Object = MibTableColumn
cagwPathCurrentSessionsRev1 = _CagwPathCurrentSessionsRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 6),
    _CagwPathCurrentSessionsRev1_Type()
)
cagwPathCurrentSessionsRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathCurrentSessionsRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathCurrentSessionsRev1.setUnits("sessions")
if mibBuilder.loadTexts:
    cagwPathCurrentSessionsRev1.setDescription("Number of Sessions over the path.")
_CagwPathCurrentFlowsRev1_Type = Gauge32
_CagwPathCurrentFlowsRev1_Object = MibTableColumn
cagwPathCurrentFlowsRev1 = _CagwPathCurrentFlowsRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 7),
    _CagwPathCurrentFlowsRev1_Type()
)
cagwPathCurrentFlowsRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathCurrentFlowsRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathCurrentFlowsRev1.setUnits("flows")
if mibBuilder.loadTexts:
    cagwPathCurrentFlowsRev1.setDescription("Number of Flows over the path.")
_CagwPathIpGrePacketsSentRev1_Type = Counter32
_CagwPathIpGrePacketsSentRev1_Object = MibTableColumn
cagwPathIpGrePacketsSentRev1 = _CagwPathIpGrePacketsSentRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 8),
    _CagwPathIpGrePacketsSentRev1_Type()
)
cagwPathIpGrePacketsSentRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathIpGrePacketsSentRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathIpGrePacketsSentRev1.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPathIpGrePacketsSentRev1.setDescription("Total Number of packets sent over the path on IP convergence sublayer.")
_CagwPathIpGreBytesSentRev1_Type = Counter64
_CagwPathIpGreBytesSentRev1_Object = MibTableColumn
cagwPathIpGreBytesSentRev1 = _CagwPathIpGreBytesSentRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 9),
    _CagwPathIpGreBytesSentRev1_Type()
)
cagwPathIpGreBytesSentRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathIpGreBytesSentRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathIpGreBytesSentRev1.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwPathIpGreBytesSentRev1.setDescription("Total Number of bytes sent over the path on IP convergence sublayer.")
_CagwPathIpGrePacketsReceivedRev1_Type = Counter32
_CagwPathIpGrePacketsReceivedRev1_Object = MibTableColumn
cagwPathIpGrePacketsReceivedRev1 = _CagwPathIpGrePacketsReceivedRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 10),
    _CagwPathIpGrePacketsReceivedRev1_Type()
)
cagwPathIpGrePacketsReceivedRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathIpGrePacketsReceivedRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathIpGrePacketsReceivedRev1.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPathIpGrePacketsReceivedRev1.setDescription("Total Number of packets received over the path on IP convergence sublayer.")
_CagwPathIpGreBytesReceivedRev1_Type = Counter64
_CagwPathIpGreBytesReceivedRev1_Object = MibTableColumn
cagwPathIpGreBytesReceivedRev1 = _CagwPathIpGreBytesReceivedRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 11),
    _CagwPathIpGreBytesReceivedRev1_Type()
)
cagwPathIpGreBytesReceivedRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathIpGreBytesReceivedRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathIpGreBytesReceivedRev1.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwPathIpGreBytesReceivedRev1.setDescription("Total Number of bytes received over the path on IP convergence sublayer.")
_CagwPathEthGrePacketsSentRev1_Type = Counter32
_CagwPathEthGrePacketsSentRev1_Object = MibTableColumn
cagwPathEthGrePacketsSentRev1 = _CagwPathEthGrePacketsSentRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 12),
    _CagwPathEthGrePacketsSentRev1_Type()
)
cagwPathEthGrePacketsSentRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathEthGrePacketsSentRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathEthGrePacketsSentRev1.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPathEthGrePacketsSentRev1.setDescription("Total Number of packets sent over the path on ethernet convergence sublayer.")
_CagwPathEthGreBytesSentRev1_Type = Counter64
_CagwPathEthGreBytesSentRev1_Object = MibTableColumn
cagwPathEthGreBytesSentRev1 = _CagwPathEthGreBytesSentRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 13),
    _CagwPathEthGreBytesSentRev1_Type()
)
cagwPathEthGreBytesSentRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathEthGreBytesSentRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathEthGreBytesSentRev1.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwPathEthGreBytesSentRev1.setDescription("Total Number of bytes sent over the path on ethernet convergence sublayer.")
_CagwPathEthGrePacketsReceivedRev1_Type = Counter32
_CagwPathEthGrePacketsReceivedRev1_Object = MibTableColumn
cagwPathEthGrePacketsReceivedRev1 = _CagwPathEthGrePacketsReceivedRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 14),
    _CagwPathEthGrePacketsReceivedRev1_Type()
)
cagwPathEthGrePacketsReceivedRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathEthGrePacketsReceivedRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathEthGrePacketsReceivedRev1.setUnits("packets")
if mibBuilder.loadTexts:
    cagwPathEthGrePacketsReceivedRev1.setDescription("Total Number of packets received over the path on ethernet convergence sublayer.")
_CagwPathEthGreBytesReceivedRev1_Type = Counter64
_CagwPathEthGreBytesReceivedRev1_Object = MibTableColumn
cagwPathEthGreBytesReceivedRev1 = _CagwPathEthGreBytesReceivedRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 5, 2, 1, 15),
    _CagwPathEthGreBytesReceivedRev1_Type()
)
cagwPathEthGreBytesReceivedRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwPathEthGreBytesReceivedRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathEthGreBytesReceivedRev1.setUnits("bytes")
if mibBuilder.loadTexts:
    cagwPathEthGreBytesReceivedRev1.setDescription("Total Number of bytes received over the path on ethernet convergence sublayer.")
_CagwArpStatistics_ObjectIdentity = ObjectIdentity
cagwArpStatistics = _CagwArpStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 6)
)
_CagwArpStatisticsTable_Object = MibTable
cagwArpStatisticsTable = _CagwArpStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 6, 1)
)
if mibBuilder.loadTexts:
    cagwArpStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cagwArpStatisticsTable.setDescription("The ARP Statistics Table contains Statistics about ARP requests handled by the ASN-GW.")
_CagwArpStatisticsEntry_Object = MibTableRow
cagwArpStatisticsEntry = _CagwArpStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 6, 1, 1)
)
cagwArpStatisticsEntry.setIndexNames(
    (0, "CISCO-ASN-GATEWAY-MIB", "cagwInstanceIndex"),
)
if mibBuilder.loadTexts:
    cagwArpStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cagwArpStatisticsEntry.setDescription("ASN-GW ARP statistics entry.")
_CagwArpReqReceived_Type = Counter32
_CagwArpReqReceived_Object = MibTableColumn
cagwArpReqReceived = _CagwArpReqReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 6, 1, 1, 1),
    _CagwArpReqReceived_Type()
)
cagwArpReqReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwArpReqReceived.setStatus("current")
if mibBuilder.loadTexts:
    cagwArpReqReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cagwArpReqReceived.setDescription("The number of ARP requests received.")
_CagwArpReplySent_Type = Counter32
_CagwArpReplySent_Object = MibTableColumn
cagwArpReplySent = _CagwArpReplySent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 6, 1, 1, 2),
    _CagwArpReplySent_Type()
)
cagwArpReplySent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwArpReplySent.setStatus("current")
if mibBuilder.loadTexts:
    cagwArpReplySent.setUnits("packets")
if mibBuilder.loadTexts:
    cagwArpReplySent.setDescription("The number of ARP replies sent.")
_CagwArpPacketsDropped_Type = Counter32
_CagwArpPacketsDropped_Object = MibTableColumn
cagwArpPacketsDropped = _CagwArpPacketsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 3, 6, 1, 1, 3),
    _CagwArpPacketsDropped_Type()
)
cagwArpPacketsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwArpPacketsDropped.setStatus("current")
if mibBuilder.loadTexts:
    cagwArpPacketsDropped.setUnits("packets")
if mibBuilder.loadTexts:
    cagwArpPacketsDropped.setDescription("The number of ARP packets dropped.")
_CagwNotifMgmt_ObjectIdentity = ObjectIdentity
cagwNotifMgmt = _CagwNotifMgmt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4)
)


class _CagwNotifEnabled_Type(TruthValue):
    """Custom type cagwNotifEnabled based on TruthValue"""
    defaultValue = 2


_CagwNotifEnabled_Type.__name__ = "TruthValue"
_CagwNotifEnabled_Object = MibScalar
cagwNotifEnabled = _CagwNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 1),
    _CagwNotifEnabled_Type()
)
cagwNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cagwNotifEnabled.setDescription("Indicates whether notifications are generated by the device. - When set to 'true' it will enable all the traps - When set to 'false' it will disable all the traps This object will remain 'true' as long as any trap is enabled.")


class _CagwNotifSeverityLevel_Type(CiscoAlarmSeverity):
    """Custom type cagwNotifSeverityLevel based on CiscoAlarmSeverity"""
    defaultValue = 7


_CagwNotifSeverityLevel_Type.__name__ = "CiscoAlarmSeverity"
_CagwNotifSeverityLevel_Object = MibScalar
cagwNotifSeverityLevel = _CagwNotifSeverityLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 2),
    _CagwNotifSeverityLevel_Type()
)
cagwNotifSeverityLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwNotifSeverityLevel.setStatus("current")
if mibBuilder.loadTexts:
    cagwNotifSeverityLevel.setDescription("This object is used to indicate which severity of notifications are generated by the device. The following is a list of severities from highest to lowest and these value are defined in the CiscoAlarmSeverity textual convention from CISCO-TC. critical(3) - highest severity major(4) minor(5) warning(6) info(7) - lowest severity All notification with a severity higher or equal to the this object will be generated. This object cannot be set to cleared(1) or indeterminate(2).")


class _CagwRepeatNotifInterval_Type(Integer32):
    """Custom type cagwRepeatNotifInterval based on Integer32"""
    defaultValue = 300

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(60, 3600),
    )


_CagwRepeatNotifInterval_Type.__name__ = "Integer32"
_CagwRepeatNotifInterval_Object = MibScalar
cagwRepeatNotifInterval = _CagwRepeatNotifInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 3),
    _CagwRepeatNotifInterval_Type()
)
cagwRepeatNotifInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwRepeatNotifInterval.setStatus("current")
if mibBuilder.loadTexts:
    cagwRepeatNotifInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cagwRepeatNotifInterval.setDescription("The purpose of this object is to define the length of interval used to prevent the excessive generations of notifications. Notification related to the same event(alarm) will be suppressed for the duration of the interval. Notifications for the same entity(object with same indexes) will be suppressed for length of interval. For example, the ciscoAgwMaxBaseStationExceededOnsetNotif and ciscoAgwMaxBaseStationExceededAbateNotif notification are used to indicate the event were the number of basestations that can be supported has been reached and requests from additional base stations will be reject. Here is an example of how the suppression mechanism works: cagwMaxBaseStationExceededNotifThreshold = 90% cagwMaximumBaseStations = 1000 threshold = 900 Time 9:00:00 cagwCurrentBaseStations = 901 device sends ciscoAgwMaxBaseStationExceededOnsetNotif Time 9:00:04 cagwCurrentBaseStations = 899 device does not send ciscoAgwMaxBaseStationExceededAbateNotif Time 9:00:07 cagwCurrentBaseStations = 901 device does not send ciscoAgwMaxBaseStationExceededOnsetNotif Time 9:00:11 cagwCurrentBaseStations = 899 device does not send ciscoAgwMaxBaseStationExceededAbateNotif . . Time 9:05:00 Interval Ends and cagwCurrentBaseStations = 822 device sends ciscoAgwMaxBaseStationExceededAbateNotif When this object is set to zero notification will not be suppressed.")
_CagwGeneratedNotifs_Type = Counter32
_CagwGeneratedNotifs_Object = MibScalar
cagwGeneratedNotifs = _CagwGeneratedNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 4),
    _CagwGeneratedNotifs_Type()
)
cagwGeneratedNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwGeneratedNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cagwGeneratedNotifs.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwGeneratedNotifs.setDescription("The number of notifications that have been generated for this management information base.")
_CagwIgnoredNotifs_Type = Counter32
_CagwIgnoredNotifs_Object = MibScalar
cagwIgnoredNotifs = _CagwIgnoredNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 5),
    _CagwIgnoredNotifs_Type()
)
cagwIgnoredNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIgnoredNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cagwIgnoredNotifs.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwIgnoredNotifs.setDescription("The number of notification that were not sent because the notifications specified severity was lower than the minimum defined by cagwNotifSeverityLevel object or because the notification supression mechanism described in cagwRepeatNotifInterval blocked the notification.")


class _CagwServiceNotifEnabled_Type(TruthValue):
    """Custom type cagwServiceNotifEnabled based on TruthValue"""
    defaultValue = 2


_CagwServiceNotifEnabled_Type.__name__ = "TruthValue"
_CagwServiceNotifEnabled_Object = MibScalar
cagwServiceNotifEnabled = _CagwServiceNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 11),
    _CagwServiceNotifEnabled_Type()
)
cagwServiceNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwServiceNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cagwServiceNotifEnabled.setDescription("Indicates whether ciscoAgwServiceDownNotif and ciscoAgwServiceUpNotif notifications will be generated by the device as follows. 'true' - Notification generation is enabled. 'false' - Notification generation is disabled.")


class _CagwServiceNotifSeverity_Type(CiscoAlarmSeverity):
    """Custom type cagwServiceNotifSeverity based on CiscoAlarmSeverity"""
    defaultValue = 3


_CagwServiceNotifSeverity_Type.__name__ = "CiscoAlarmSeverity"
_CagwServiceNotifSeverity_Object = MibScalar
cagwServiceNotifSeverity = _CagwServiceNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 12),
    _CagwServiceNotifSeverity_Type()
)
cagwServiceNotifSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwServiceNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cagwServiceNotifSeverity.setDescription("Indicates the severity of the ciscoAgwServiceDownNotif notification. The severity of ciscoAgwServiceUpNotif is 'cleared'. This object cannot be set to cleared(1) or indeterminate(2).")
_CagwGeneratedServiceNotifs_Type = Counter32
_CagwGeneratedServiceNotifs_Object = MibScalar
cagwGeneratedServiceNotifs = _CagwGeneratedServiceNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 13),
    _CagwGeneratedServiceNotifs_Type()
)
cagwGeneratedServiceNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwGeneratedServiceNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cagwGeneratedServiceNotifs.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwGeneratedServiceNotifs.setDescription("The number of ciscoAgwServiceDownNotif notifications that have been generated. Discontinuites in the value of this counter can occur at re-initialization of the management system or reloading of the device.")
_CagwIgnoredServiceNotifs_Type = Counter32
_CagwIgnoredServiceNotifs_Object = MibScalar
cagwIgnoredServiceNotifs = _CagwIgnoredServiceNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 14),
    _CagwIgnoredServiceNotifs_Type()
)
cagwIgnoredServiceNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIgnoredServiceNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cagwIgnoredServiceNotifs.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwIgnoredServiceNotifs.setDescription("The number of ciscoAgwServiceDownNotif notifications that were not generated because the notification specified severity was lower than the minimum defined by cagwNotifSeverityLevel object or because the notification supression mechanism described in cagwRepeatNotifInterval blocked the notification.")


class _CagwMaxBaseStationExceededNotifEnabled_Type(TruthValue):
    """Custom type cagwMaxBaseStationExceededNotifEnabled based on TruthValue"""
    defaultValue = 2


_CagwMaxBaseStationExceededNotifEnabled_Type.__name__ = "TruthValue"
_CagwMaxBaseStationExceededNotifEnabled_Object = MibScalar
cagwMaxBaseStationExceededNotifEnabled = _CagwMaxBaseStationExceededNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 21),
    _CagwMaxBaseStationExceededNotifEnabled_Type()
)
cagwMaxBaseStationExceededNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwMaxBaseStationExceededNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cagwMaxBaseStationExceededNotifEnabled.setDescription("Indicates whether ciscoAgwMaxBaseStationExceededUpNotif and ciscoAgwMaxBaseStationExceededDownNotif notifications will be generated by the device as follows. 'true' - Notification generation is enabled. 'false' - Notification generation is disabled.")


class _CagwMaxBaseStationExceededNotifSeverity_Type(CiscoAlarmSeverity):
    """Custom type cagwMaxBaseStationExceededNotifSeverity based on CiscoAlarmSeverity"""
    defaultValue = 4


_CagwMaxBaseStationExceededNotifSeverity_Type.__name__ = "CiscoAlarmSeverity"
_CagwMaxBaseStationExceededNotifSeverity_Object = MibScalar
cagwMaxBaseStationExceededNotifSeverity = _CagwMaxBaseStationExceededNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 22),
    _CagwMaxBaseStationExceededNotifSeverity_Type()
)
cagwMaxBaseStationExceededNotifSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwMaxBaseStationExceededNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cagwMaxBaseStationExceededNotifSeverity.setDescription("Indicates the severity of the ciscoAgwMaxBaseStationExceededOnsetNotif notification. The severity of ciscoAgwMaxBaseStationExceededAbateNotif is 'cleared'. This object cannot be set to cleared(1) or indeterminate(2).")


class _CagwMaxBaseStationExceededNotifThreshold_Type(Integer32):
    """Custom type cagwMaxBaseStationExceededNotifThreshold based on Integer32"""
    defaultValue = 90

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(25, 100),
    )


_CagwMaxBaseStationExceededNotifThreshold_Type.__name__ = "Integer32"
_CagwMaxBaseStationExceededNotifThreshold_Object = MibScalar
cagwMaxBaseStationExceededNotifThreshold = _CagwMaxBaseStationExceededNotifThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 23),
    _CagwMaxBaseStationExceededNotifThreshold_Type()
)
cagwMaxBaseStationExceededNotifThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwMaxBaseStationExceededNotifThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cagwMaxBaseStationExceededNotifThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    cagwMaxBaseStationExceededNotifThreshold.setDescription("This object defines a threshold used to indicate when to generate the ciscoAgwMaxBaseStationExceededOnsetNotif and ciscoAgwMaxBaseStationExceededAbateNotif notifications. The threshold is the percentage of the base stations defined by the cagwMaximumBaseStations object. A value of 0 disables both notifications. Here is an example. cagwMaximumBaseStations = 500 cagwMaxBaseStationExceededNotifThreshold = 90 Threshold is 450 base stations. Therefore, the ciscoAgwMaxBaseStationExceededOnsetNotif will be generated when the cagwCurrentBaseStations is greater than or equal to this threshold. The ciscoAgwMaxBaseStationExceededAbateNotif will be generated when the cagwCurrentBaseStations drops below the value of this threshold. Both of these notification can be suppressed as described in the cagwRepeatNotifInterval object.")
_CagwGeneratedMaxBsNotifs_Type = Counter32
_CagwGeneratedMaxBsNotifs_Object = MibScalar
cagwGeneratedMaxBsNotifs = _CagwGeneratedMaxBsNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 24),
    _CagwGeneratedMaxBsNotifs_Type()
)
cagwGeneratedMaxBsNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwGeneratedMaxBsNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cagwGeneratedMaxBsNotifs.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwGeneratedMaxBsNotifs.setDescription("The number of ciscoAgwMaxBaseStationExceededOnsetNotif notifications that have been generated. Discontinuities in the value of this counter can occur at the re-initialization of the management system or reloading of the device.")
_CagwIgnoredMaxBsNotifs_Type = Counter32
_CagwIgnoredMaxBsNotifs_Object = MibScalar
cagwIgnoredMaxBsNotifs = _CagwIgnoredMaxBsNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 25),
    _CagwIgnoredMaxBsNotifs_Type()
)
cagwIgnoredMaxBsNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIgnoredMaxBsNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cagwIgnoredMaxBsNotifs.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwIgnoredMaxBsNotifs.setDescription("The number of ciscoAgwMaxBaseStationExceededOnsetNotif notifications that were not generated because the notification specified severity was lower than the minimum defined by cagwNotifSeverityLevel object or because the notification supression mechanism described in cagwRepeatNotifInterval blocked the notification.")


class _CagwMaxSubscribersExceededNotifEnabled_Type(TruthValue):
    """Custom type cagwMaxSubscribersExceededNotifEnabled based on TruthValue"""
    defaultValue = 2


_CagwMaxSubscribersExceededNotifEnabled_Type.__name__ = "TruthValue"
_CagwMaxSubscribersExceededNotifEnabled_Object = MibScalar
cagwMaxSubscribersExceededNotifEnabled = _CagwMaxSubscribersExceededNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 31),
    _CagwMaxSubscribersExceededNotifEnabled_Type()
)
cagwMaxSubscribersExceededNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwMaxSubscribersExceededNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cagwMaxSubscribersExceededNotifEnabled.setDescription("Indicates whether ciscoAgwMaxSubscribersExceededUpNotif and ciscoAgwMaxSubscribersExceededDownNotif notifications will be generated by the device as follows. 'true' - Notification generation is enabled. 'false' - Notification generation is disabled.")


class _CagwMaxSubscribersExceededNotifSeverity_Type(CiscoAlarmSeverity):
    """Custom type cagwMaxSubscribersExceededNotifSeverity based on CiscoAlarmSeverity"""
    defaultValue = 4


_CagwMaxSubscribersExceededNotifSeverity_Type.__name__ = "CiscoAlarmSeverity"
_CagwMaxSubscribersExceededNotifSeverity_Object = MibScalar
cagwMaxSubscribersExceededNotifSeverity = _CagwMaxSubscribersExceededNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 32),
    _CagwMaxSubscribersExceededNotifSeverity_Type()
)
cagwMaxSubscribersExceededNotifSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwMaxSubscribersExceededNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cagwMaxSubscribersExceededNotifSeverity.setDescription("Indicates the severity of the ciscoAgwMaxSubscribersExceededOnsetNotif notification. The severity of ciscoAgwMaxSubscribersExceededAbateNotif is 'cleared'. This object cannot be set to cleared(1) or indeterminate(2).")


class _CagwMaxSubscribersExceededNotifThreshold_Type(Integer32):
    """Custom type cagwMaxSubscribersExceededNotifThreshold based on Integer32"""
    defaultValue = 90

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(25, 100),
    )


_CagwMaxSubscribersExceededNotifThreshold_Type.__name__ = "Integer32"
_CagwMaxSubscribersExceededNotifThreshold_Object = MibScalar
cagwMaxSubscribersExceededNotifThreshold = _CagwMaxSubscribersExceededNotifThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 33),
    _CagwMaxSubscribersExceededNotifThreshold_Type()
)
cagwMaxSubscribersExceededNotifThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cagwMaxSubscribersExceededNotifThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cagwMaxSubscribersExceededNotifThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    cagwMaxSubscribersExceededNotifThreshold.setDescription("This object defines a threshold used to indicate when to generate the ciscoAgwMaxSubscribersExceededOnsetNotif and ciscoAgwMaxSubscribersExceededAbateNotif notifications. The threshold is the percentage of the subscribers defined by the cagwMaximumSubscribers object. A value of 0 disables both notifications. Here is an example. cagwMaximumSubscribers = 20000 cagwMaxSubscribersExceededNotifThreshold = 90 Threshold is 18000 subscribers. Therefore, the ciscoAgwMaxSubscribersExceededOnsetNotif will be generated when the cagwCurrentSubscribers is greater than or equal to this threshold. The ciscoAgwMaxSubscribersExceededAbateNotif will be generated when the cagwCurrentSubscribers drops below the value of this threshold. Both of these notification can be suppressed as described in the cagwRepeatNotifInterval object.")
_CagwGeneratedMaxSubscNotifs_Type = Counter32
_CagwGeneratedMaxSubscNotifs_Object = MibScalar
cagwGeneratedMaxSubscNotifs = _CagwGeneratedMaxSubscNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 34),
    _CagwGeneratedMaxSubscNotifs_Type()
)
cagwGeneratedMaxSubscNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwGeneratedMaxSubscNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cagwGeneratedMaxSubscNotifs.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwGeneratedMaxSubscNotifs.setDescription("The number of ciscoAgwMaxSubscribersExceededOnsetNotif notifications that have been generated. Discontinuites in the value of this counter can occur at re-initialization of the management system or reloading of the device.")
_CagwIgnoredMaxSubscNotifs_Type = Counter32
_CagwIgnoredMaxSubscNotifs_Object = MibScalar
cagwIgnoredMaxSubscNotifs = _CagwIgnoredMaxSubscNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 4, 35),
    _CagwIgnoredMaxSubscNotifs_Type()
)
cagwIgnoredMaxSubscNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwIgnoredMaxSubscNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cagwIgnoredMaxSubscNotifs.setUnits("notifications")
if mibBuilder.loadTexts:
    cagwIgnoredMaxSubscNotifs.setDescription("The number of ciscoAgwMaxSubscribersExceededOnsetNotif notifications that were not generated because the notification specified severity was lower than the minimum defined by cagwNotifSeverityLevel object or because the notification supression mechanism described in cagwRepeatNotifInterval blocked the notification.")
_CagwNotifInfo_ObjectIdentity = ObjectIdentity
cagwNotifInfo = _CagwNotifInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 5)
)
_CagwImpactedIpType_Type = InetAddressType
_CagwImpactedIpType_Object = MibScalar
cagwImpactedIpType = _CagwImpactedIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 5, 1),
    _CagwImpactedIpType_Type()
)
cagwImpactedIpType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwImpactedIpType.setStatus("current")
if mibBuilder.loadTexts:
    cagwImpactedIpType.setDescription("This object provides the type of the address contained in the cagwImpactedIp object.")
_CagwImpactedIp_Type = InetAddress
_CagwImpactedIp_Object = MibScalar
cagwImpactedIp = _CagwImpactedIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 5, 2),
    _CagwImpactedIp_Type()
)
cagwImpactedIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwImpactedIp.setStatus("current")
if mibBuilder.loadTexts:
    cagwImpactedIp.setDescription("This is the address of the device impacted by the event that caused the generation of the notification containing this object.")


class _CagwImpactedReason_Type(Integer32):
    """Custom type cagwImpactedReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("limit", 1))
    )


_CagwImpactedReason_Type.__name__ = "Integer32"
_CagwImpactedReason_Object = MibScalar
cagwImpactedReason = _CagwImpactedReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 5, 3),
    _CagwImpactedReason_Type()
)
cagwImpactedReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwImpactedReason.setStatus("current")
if mibBuilder.loadTexts:
    cagwImpactedReason.setDescription("This is the reason for generating this notification.")
_CagwImpactedInfo_Type = SnmpAdminString
_CagwImpactedInfo_Object = MibScalar
cagwImpactedInfo = _CagwImpactedInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 1, 5, 4),
    _CagwImpactedInfo_Type()
)
cagwImpactedInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cagwImpactedInfo.setStatus("current")
if mibBuilder.loadTexts:
    cagwImpactedInfo.setDescription("Additional information regarding this notification.")
_CiscoAgwMIBConform_ObjectIdentity = ObjectIdentity
ciscoAgwMIBConform = _CiscoAgwMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2)
)
_CiscoAgwMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAgwMIBCompliances = _CiscoAgwMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 1)
)
_CiscoAgwMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAgwMIBGroups = _CiscoAgwMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2)
)

# Managed Objects groups

cagwInstanceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 1)
)
cagwInstanceGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstancePhysicalIndex"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwInstanceDescription"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwInstanceVersion"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwInstanceOperState"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwInstanceSessionRedundancyAdmin"))
)
if mibBuilder.loadTexts:
    cagwInstanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cagwInstanceGroup.setDescription("These objects describe the ASN-GW instances.")

cagwStateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 2)
)
cagwStateGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwMaximumBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaximumSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaximumFlowsPerSession"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentDataPaths"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNetworkBehindMs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPendingSignalingPkts"))
)
if mibBuilder.loadTexts:
    cagwStateGroup.setStatus("current")
if mibBuilder.loadTexts:
    cagwStateGroup.setDescription("These objects describe the state of the ASN GW.")

cagwGlobalStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 3)
)
cagwGlobalStatisticsGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwCreatedSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedDataPaths"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedDataPaths"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwProcessedSignalingPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRequeuedSignalingPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCongestionSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceDisabledSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceNotReadySignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEncapErrorSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDisposedSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEncapErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwInvalidAddressDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceDisabledDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwInvalidProtocolTypeDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwLengthErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwAbsentKeyDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFlowNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFlowPathNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFlowPathInvalidSourceDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSessionNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSubscriberNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwChecksumErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIngressFilteringDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSequenceNumberErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFragmentedDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFramedRouteInserted"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFramedRouteInsertFailed"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFramedRouteDeleted"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceFlowProfileNotFound"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwQosProfileNotFound"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwClassifierProfileNotFound"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwReceivedDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwReceivedDataBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSentDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSentDataBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSessionsDeletedByAgw"))
)
if mibBuilder.loadTexts:
    cagwGlobalStatisticsGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwGlobalStatisticsGroup.setDescription("These objects describe the statistics of the ASN GW.")

cagwDhcpStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 4)
)
cagwDhcpStatisticsGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwDhcpDiscoverPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpOfferPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpRequestPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpDeclinePackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpAckPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpNakPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpReleasePackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpInformPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpLeaseQueryPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpUnknownPackets"))
)
if mibBuilder.loadTexts:
    cagwDhcpStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpStatisticsGroup.setDescription("These objects describe the DHCP statistics of the ASN GW.")

cagwMessageStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 5)
)
cagwMessageStatisticsGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwMsgSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMsgReceived"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMsgResent"))
)
if mibBuilder.loadTexts:
    cagwMessageStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cagwMessageStatisticsGroup.setDescription("These objects describe the Message statistics of the ASN GW. See reference [1] for a description of the R6 protocol and message types.")

cagwUserGrpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 6)
)
cagwUserGrpGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpServiceMode"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCreatedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpDeletedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCurrentSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCreatedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpDeletedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCurrentFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpPacketsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpBytesSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpPacketsReceived"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpBytesReceived"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpInvalidSourcePacketsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpInvalidSourceBytesDrops"))
)
if mibBuilder.loadTexts:
    cagwUserGrpGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cagwUserGrpGroup.setDescription("These objects describe the state of a User Group.")

cagwPathGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 7)
)
cagwPathGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwPathLocalIpType"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathLocalIp"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathCurrentSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathCurrentFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathPacketsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathBytesSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathPacketsReceived"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathBytesReceived"))
)
if mibBuilder.loadTexts:
    cagwPathGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwPathGroup.setDescription("These objects describe the Path statistics of the ASN GW.")

cagwNotifInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 8)
)
cagwNotifInfoGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwImpactedIpType"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwImpactedIp"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwImpactedReason"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwImpactedInfo"))
)
if mibBuilder.loadTexts:
    cagwNotifInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cagwNotifInfoGroup.setDescription("These objects are used for notification only.")

cagwNotifMgmtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 9)
)
cagwNotifMgmtGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwNotifEnabled"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifSeverityLevel"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRepeatNotifInterval"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwGeneratedNotifs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIgnoredNotifs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceNotifEnabled"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceNotifSeverity"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwGeneratedServiceNotifs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIgnoredServiceNotifs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaxBaseStationExceededNotifEnabled"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaxBaseStationExceededNotifSeverity"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaxBaseStationExceededNotifThreshold"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwGeneratedMaxBsNotifs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIgnoredMaxBsNotifs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaxSubscribersExceededNotifEnabled"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaxSubscribersExceededNotifSeverity"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaxSubscribersExceededNotifThreshold"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwGeneratedMaxSubscNotifs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIgnoredMaxSubscNotifs"))
)
if mibBuilder.loadTexts:
    cagwNotifMgmtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cagwNotifMgmtGroup.setDescription("These objects describe the notification history of the ASN GW.")

cagwGlobalStatisticsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 11)
)
cagwGlobalStatisticsGroupRev1.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwCreatedSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedDataPaths"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedDataPaths"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwProcessedSignalingPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRequeuedSignalingPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCongestionSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceDisabledSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceNotReadySignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEncapErrorSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDisposedSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEncapErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwInvalidAddressDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceDisabledDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwInvalidProtocolTypeDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwLengthErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwAbsentKeyDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFlowNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFlowPathNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFlowPathInvalidSourceDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSessionNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSubscriberNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwChecksumErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIngressFilteringDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSequenceNumberErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFragmentedDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFramedRouteInserted"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFramedRouteInsertFailed"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFramedRouteDeleted"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceFlowProfileNotFound"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwQosProfileNotFound"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwClassifierProfileNotFound"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSessionsDeletedByAgw"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreReceivedDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreReceivedDataBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreSentDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreSentDataBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreReceivedDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreReceivedDataBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreSentDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreSentDataBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwAgedOutStaticHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSuccessfulHandoff"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFailedHandoff"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSuccessfulCMACKeyUpdate"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFailedCMACKeyUpdate"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSuccessfulSecurityKeyExchange"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFailedSecurityKeyExchange"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreReceivedRedirectedPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreReceivedRedirectedBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreReceivedRedirectedPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreReceivedRedirectedBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwThrottlingOfPuntsDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwLearningUpstreamDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPuntedDataPkts"))
)
if mibBuilder.loadTexts:
    cagwGlobalStatisticsGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    cagwGlobalStatisticsGroupRev1.setDescription("These objects describe the statistics of the ASN GW.")

cagwUserGrpGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 12)
)
cagwUserGrpGroupRev1.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpServiceMode"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCreatedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpDeletedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCurrentSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCreatedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpDeletedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCurrentFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpInvalidSourcePacketsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpInvalidSourceBytesDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpIpGrePacketsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpIpGreBytesSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpIpGrePacketsReceived"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpIpGreBytesReceived"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpEthGrePacketsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpEthGreBytesSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpEthGrePacketsReceived"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpEthGreBytesReceived"))
)
if mibBuilder.loadTexts:
    cagwUserGrpGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpGroupRev1.setDescription("These objects describe the state of a User Group.")

cagwPathGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 13)
)
cagwPathGroupRev1.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwPathLocalIpTypeRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathLocalIpRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathCurrentSessionsRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathCurrentFlowsRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathIpGrePacketsSentRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathIpGreBytesSentRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathIpGrePacketsReceivedRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathIpGreBytesReceivedRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathEthGrePacketsSentRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathEthGreBytesSentRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathEthGrePacketsReceivedRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathEthGreBytesReceivedRev1"))
)
if mibBuilder.loadTexts:
    cagwPathGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cagwPathGroupRev1.setDescription("These objects describe the Path statistics of the ASN GW.")

cagwArpStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 14)
)
cagwArpStatisticsGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwArpReqReceived"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwArpReplySent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwArpPacketsDropped"))
)
if mibBuilder.loadTexts:
    cagwArpStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cagwArpStatisticsGroup.setDescription("These objects describe the ARP statistics of the ASN GW.")

cagwStateGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 15)
)
cagwStateGroupSup1.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwCurrentFramedRoutes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentFramedRouteSubs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentAutoProvSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentSessionsWithIpPktsRedir"))
)
if mibBuilder.loadTexts:
    cagwStateGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cagwStateGroupSup1.setDescription("Additonal object to describe the state of the ASN GW.")

cagwGlobalStatisticsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 16)
)
cagwGlobalStatisticsGroupRev2.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwCreatedSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedDataPaths"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedDataPaths"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwProcessedSignalingPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRequeuedSignalingPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCongestionSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceDisabledSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceNotReadySignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEncapErrorSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDisposedSignalingPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEncapErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwInvalidAddressDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceDisabledDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwInvalidProtocolTypeDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwLengthErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwAbsentKeyDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFlowNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFlowPathNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFlowPathInvalidSourceDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSessionNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSubscriberNotFoundDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwChecksumErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIngressFilteringDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSequenceNumberErrorDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFragmentedDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceFlowProfileNotFound"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwQosProfileNotFound"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwClassifierProfileNotFound"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedFlows"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSessionsDeletedByAgw"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreReceivedDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreReceivedDataBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreSentDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreSentDataBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreReceivedDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreReceivedDataBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreSentDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreSentDataBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwAgedOutStaticHosts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSuccessfulHandoff"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFailedHandoff"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSuccessfulCMACKeyUpdate"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFailedCMACKeyUpdate"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSuccessfulSecurityKeyExchange"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwFailedSecurityKeyExchange"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreReceivedRedirectedPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIpGreReceivedRedirectedBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreReceivedRedirectedPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwEthGreReceivedRedirectedBytes"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwThrottlingOfPuntsDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwLearningUpstreamDataPktsDrops"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPuntedDataPkts"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedSessionUnapprovedBs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPktsDroppedStaticIpHostNotAllowed"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPktsDroppedMulticastBroadcast"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwSlaProfileNotFound"))
)
if mibBuilder.loadTexts:
    cagwGlobalStatisticsGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cagwGlobalStatisticsGroupRev2.setDescription("These objects describe the statistics of the ASN GW.")

cagwUserGrpGroupRev1Sup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 17)
)
cagwUserGrpGroupRev1Sup1.setObjects(
    ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpOverwritten")
)
if mibBuilder.loadTexts:
    cagwUserGrpGroupRev1Sup1.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpGroupRev1Sup1.setDescription("Additional object to describe the state of a User Group.")

cagwStateGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 18)
)
cagwStateGroupSup2.setObjects(
    ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentPmipEnabledSubs")
)
if mibBuilder.loadTexts:
    cagwStateGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    cagwStateGroupSup2.setDescription("Additonal object to describe the state of the ASN GW.")

cagwUserGrpGroupRev1Sup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 19)
)
cagwUserGrpGroupRev1Sup2.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpPodReqRecv"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpPodSuccessNotifsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpPodFailureNotifsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCoaReqRecv"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCoaSuccessNotifsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpCoaFailureNotifsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpRejSession"))
)
if mibBuilder.loadTexts:
    cagwUserGrpGroupRev1Sup2.setStatus("current")
if mibBuilder.loadTexts:
    cagwUserGrpGroupRev1Sup2.setDescription("Additional object to describe the state of a User Group.")

cagwGlobalStatisticsGroupRev2Sup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 20)
)
cagwGlobalStatisticsGroupRev2Sup1.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwPktsDroppedMipIncomplete"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCreatedPmipEnabledSubs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDeletedPmipEnabledSubs"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPktsDropPmipStaticIpHost"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeEntryMsBsInitiated"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeEntryBwgInitiated"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeEntryFailures"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeExitMsBsInitiated"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeExitBwgInitiated"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeExitFailures"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeLocUpdtPgidChange"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeLocUpdtPowerDown"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeLocUpdtPeriodic"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeLocUpdtFailures"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModePageAttemptsDwnlnkData"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModePageFailuresDwnlnkData"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModePageAttemptsLocUpdt"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModePageFailuresLocUpdt"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeDirectedPagingSuccess"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeDirectedPagingRetries"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeFloodPagingSuccess"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwIdleModeFloodPagingRetries"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPodRequestsRecv"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPodSuccessNotifsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPodFailureNotifsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCoaReqRecv"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCoaSuccessNotifsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCoaFailureNotifsSent"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwHotlineUplinkPktDropAclDeny"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwHotlineDownlinkPktDropAclDeny"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUplinkPktDropUsrgrpAclDeny"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDownlinkPktDropUsrgrpAclDeny"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDownlinkPktDropPagingAclDeny"))
)
if mibBuilder.loadTexts:
    cagwGlobalStatisticsGroupRev2Sup1.setStatus("current")
if mibBuilder.loadTexts:
    cagwGlobalStatisticsGroupRev2Sup1.setDescription("Additional object to describe the statistics of the ASN GW.")

cagwDhcpProxyStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 21)
)
cagwDhcpProxyStatsGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyDiscoverPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyOfferPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyRequestPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyDeclinePackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyAckPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyNakPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyReleasePackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyInformPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyLeaseQueryPackets"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyUnknownPackets"))
)
if mibBuilder.loadTexts:
    cagwDhcpProxyStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cagwDhcpProxyStatsGroup.setDescription("Additional objects to describe the DHCP statistics of the ASN GW.")


# Notification objects

ciscoAgwServiceDownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 0, 1)
)
ciscoAgwServiceDownNotif.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstanceDescription"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceNotifSeverity"))
)
if mibBuilder.loadTexts:
    ciscoAgwServiceDownNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAgwServiceDownNotif.setDescription("A notification of this type is generated when the ASN-GW is not in service.")

ciscoAgwServiceUpNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 0, 2)
)
ciscoAgwServiceUpNotif.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstanceDescription"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwServiceNotifSeverity"))
)
if mibBuilder.loadTexts:
    ciscoAgwServiceUpNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAgwServiceUpNotif.setDescription("A notification of this type is generated when the ASN-GW is in service.")

ciscoAgwMaxBaseStationExceededOnsetNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 0, 3)
)
ciscoAgwMaxBaseStationExceededOnsetNotif.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstanceDescription"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaxBaseStationExceededNotifSeverity"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaximumBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwImpactedIpType"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwImpactedIp"))
)
if mibBuilder.loadTexts:
    ciscoAgwMaxBaseStationExceededOnsetNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAgwMaxBaseStationExceededOnsetNotif.setDescription("A notification of this type is generated when the number of base stations exceeded the percent of the maximum number of base stations as specified by the object cagwMaxBaseStationExceededNotifThreshold.")

ciscoAgwMaxBaseStationExceededAbateNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 0, 4)
)
ciscoAgwMaxBaseStationExceededAbateNotif.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstanceDescription"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaxBaseStationExceededNotifSeverity"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaximumBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentBaseStations"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedBaseStations"))
)
if mibBuilder.loadTexts:
    ciscoAgwMaxBaseStationExceededAbateNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAgwMaxBaseStationExceededAbateNotif.setDescription("A notification of this type is generated when the number of base stations goes below the percent of the maximum number of base stations as specified by the object cagwMaxBaseStationExceededNotifThreshold.")

ciscoAgwMaxSubscribersExceededOnsetNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 0, 5)
)
ciscoAgwMaxSubscribersExceededOnsetNotif.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstanceDescription"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaxSubscribersExceededNotifSeverity"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaximumSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedSessions"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwImpactedIpType"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwImpactedIp"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwImpactedInfo"))
)
if mibBuilder.loadTexts:
    ciscoAgwMaxSubscribersExceededOnsetNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAgwMaxSubscribersExceededOnsetNotif.setDescription("A notification of this type is generated when the number of subscribers exceeded the percent of the maximum number of base stations as specified by the object cagwMaxSubscribersExceededNotifThreshold.")

ciscoAgwMaxSubscribersExceededAbateNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 0, 6)
)
ciscoAgwMaxSubscribersExceededAbateNotif.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstanceDescription"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaxSubscribersExceededNotifSeverity"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMaximumSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwCurrentSubscribers"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwRejectedSessions"))
)
if mibBuilder.loadTexts:
    ciscoAgwMaxSubscribersExceededAbateNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAgwMaxSubscribersExceededAbateNotif.setDescription("A notification of this type is generated when the number of subscribers goes below the percent of the maximum number of base stations as specified by the object cagwMaxSubscribersExceededNotifThreshold.")


# Notifications groups

cagwNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 2, 10)
)
cagwNotifGroup.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "ciscoAgwServiceDownNotif"),
        ("CISCO-ASN-GATEWAY-MIB", "ciscoAgwServiceUpNotif"),
        ("CISCO-ASN-GATEWAY-MIB", "ciscoAgwMaxBaseStationExceededOnsetNotif"),
        ("CISCO-ASN-GATEWAY-MIB", "ciscoAgwMaxBaseStationExceededAbateNotif"),
        ("CISCO-ASN-GATEWAY-MIB", "ciscoAgwMaxSubscribersExceededOnsetNotif"),
        ("CISCO-ASN-GATEWAY-MIB", "ciscoAgwMaxSubscribersExceededAbateNotif"))
)
if mibBuilder.loadTexts:
    cagwNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cagwNotifGroup.setDescription("These are the notifications of the ASN GW.")


# Agent capabilities


# Module compliance

ciscoAgwMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 1, 1)
)
ciscoAgwMIBCompliance.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstanceGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwStateGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwGlobalStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMessageStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifInfoGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifMgmtGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoAgwMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoAgwMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco ASN-GW MIB")

ciscoAgwMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 1, 2)
)
ciscoAgwMIBComplianceRev1.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstanceGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwStateGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMessageStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifInfoGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifMgmtGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwGlobalStatisticsGroupRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpGroupRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathGroupRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwArpStatisticsGroup"))
)
if mibBuilder.loadTexts:
    ciscoAgwMIBComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoAgwMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco ASN-GW MIB")

ciscoAgwMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 1, 3)
)
ciscoAgwMIBComplianceRev2.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstanceGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwStateGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMessageStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifInfoGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifMgmtGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpGroupRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathGroupRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwArpStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwStateGroupSup1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwGlobalStatisticsGroupRev2"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpGroupRev1Sup1"))
)
if mibBuilder.loadTexts:
    ciscoAgwMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAgwMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco ASN-GW MIB")

ciscoAgwMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 638, 2, 1, 4)
)
ciscoAgwMIBComplianceRev3.setObjects(
      *(("CISCO-ASN-GATEWAY-MIB", "cagwInstanceGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwStateGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwMessageStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifInfoGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifMgmtGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwNotifGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpGroupRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwPathGroupRev1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwArpStatisticsGroup"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwStateGroupSup1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwGlobalStatisticsGroupRev2"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpGroupRev1Sup1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwStateGroupSup2"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwUserGrpGroupRev1Sup2"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwGlobalStatisticsGroupRev2Sup1"),
        ("CISCO-ASN-GATEWAY-MIB", "cagwDhcpProxyStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoAgwMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAgwMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco ASN-GW MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ASN-GATEWAY-MIB",
    **{"ciscoAgwMIB": ciscoAgwMIB,
       "ciscoAgwMIBNotifs": ciscoAgwMIBNotifs,
       "ciscoAgwServiceDownNotif": ciscoAgwServiceDownNotif,
       "ciscoAgwServiceUpNotif": ciscoAgwServiceUpNotif,
       "ciscoAgwMaxBaseStationExceededOnsetNotif": ciscoAgwMaxBaseStationExceededOnsetNotif,
       "ciscoAgwMaxBaseStationExceededAbateNotif": ciscoAgwMaxBaseStationExceededAbateNotif,
       "ciscoAgwMaxSubscribersExceededOnsetNotif": ciscoAgwMaxSubscribersExceededOnsetNotif,
       "ciscoAgwMaxSubscribersExceededAbateNotif": ciscoAgwMaxSubscribersExceededAbateNotif,
       "ciscoAgwMIBObjects": ciscoAgwMIBObjects,
       "cagwInstances": cagwInstances,
       "cagwInstanceTable": cagwInstanceTable,
       "cagwInstanceEntry": cagwInstanceEntry,
       "cagwInstanceIndex": cagwInstanceIndex,
       "cagwInstancePhysicalIndex": cagwInstancePhysicalIndex,
       "cagwInstanceDescription": cagwInstanceDescription,
       "cagwInstanceVersion": cagwInstanceVersion,
       "cagwInstanceOperState": cagwInstanceOperState,
       "cagwInstanceSessionRedundancyAdmin": cagwInstanceSessionRedundancyAdmin,
       "cagwState": cagwState,
       "cagwStateTable": cagwStateTable,
       "cagwStateEntry": cagwStateEntry,
       "cagwMaximumBaseStations": cagwMaximumBaseStations,
       "cagwMaximumSubscribers": cagwMaximumSubscribers,
       "cagwMaximumFlowsPerSession": cagwMaximumFlowsPerSession,
       "cagwCurrentBaseStations": cagwCurrentBaseStations,
       "cagwCurrentDataPaths": cagwCurrentDataPaths,
       "cagwCurrentSubscribers": cagwCurrentSubscribers,
       "cagwCurrentSessions": cagwCurrentSessions,
       "cagwCurrentFlows": cagwCurrentFlows,
       "cagwCurrentHosts": cagwCurrentHosts,
       "cagwNetworkBehindMs": cagwNetworkBehindMs,
       "cagwPendingSignalingPkts": cagwPendingSignalingPkts,
       "cagwCurrentFramedRoutes": cagwCurrentFramedRoutes,
       "cagwCurrentFramedRouteSubs": cagwCurrentFramedRouteSubs,
       "cagwCurrentAutoProvSessions": cagwCurrentAutoProvSessions,
       "cagwCurrentSessionsWithIpPktsRedir": cagwCurrentSessionsWithIpPktsRedir,
       "cagwCurrentPmipEnabledSubs": cagwCurrentPmipEnabledSubs,
       "cagwStatistics": cagwStatistics,
       "cagwGlobalStatistics": cagwGlobalStatistics,
       "cagwGlobalStatisticsTable": cagwGlobalStatisticsTable,
       "cagwGlobalStatisticsEntry": cagwGlobalStatisticsEntry,
       "cagwCreatedSubscribers": cagwCreatedSubscribers,
       "cagwDeletedSubscribers": cagwDeletedSubscribers,
       "cagwCreatedSessions": cagwCreatedSessions,
       "cagwDeletedSessions": cagwDeletedSessions,
       "cagwCreatedFlows": cagwCreatedFlows,
       "cagwDeletedFlows": cagwDeletedFlows,
       "cagwCreatedHosts": cagwCreatedHosts,
       "cagwDeletedHosts": cagwDeletedHosts,
       "cagwCreatedBaseStations": cagwCreatedBaseStations,
       "cagwDeletedBaseStations": cagwDeletedBaseStations,
       "cagwCreatedDataPaths": cagwCreatedDataPaths,
       "cagwDeletedDataPaths": cagwDeletedDataPaths,
       "cagwProcessedSignalingPkts": cagwProcessedSignalingPkts,
       "cagwRequeuedSignalingPkts": cagwRequeuedSignalingPkts,
       "cagwCongestionSignalingPktsDrops": cagwCongestionSignalingPktsDrops,
       "cagwServiceDisabledSignalingPktsDrops": cagwServiceDisabledSignalingPktsDrops,
       "cagwServiceNotReadySignalingPktsDrops": cagwServiceNotReadySignalingPktsDrops,
       "cagwEncapErrorSignalingPktsDrops": cagwEncapErrorSignalingPktsDrops,
       "cagwDisposedSignalingPktsDrops": cagwDisposedSignalingPktsDrops,
       "cagwEncapErrorDataPktsDrops": cagwEncapErrorDataPktsDrops,
       "cagwInvalidAddressDataPktsDrops": cagwInvalidAddressDataPktsDrops,
       "cagwServiceDisabledDataPktsDrops": cagwServiceDisabledDataPktsDrops,
       "cagwInvalidProtocolTypeDataPktsDrops": cagwInvalidProtocolTypeDataPktsDrops,
       "cagwLengthErrorDataPktsDrops": cagwLengthErrorDataPktsDrops,
       "cagwAbsentKeyDataPktsDrops": cagwAbsentKeyDataPktsDrops,
       "cagwFlowNotFoundDataPktsDrops": cagwFlowNotFoundDataPktsDrops,
       "cagwFlowPathNotFoundDataPktsDrops": cagwFlowPathNotFoundDataPktsDrops,
       "cagwFlowPathInvalidSourceDataPktsDrops": cagwFlowPathInvalidSourceDataPktsDrops,
       "cagwSessionNotFoundDataPktsDrops": cagwSessionNotFoundDataPktsDrops,
       "cagwSubscriberNotFoundDataPktsDrops": cagwSubscriberNotFoundDataPktsDrops,
       "cagwChecksumErrorDataPktsDrops": cagwChecksumErrorDataPktsDrops,
       "cagwIngressFilteringDataPktsDrops": cagwIngressFilteringDataPktsDrops,
       "cagwSequenceNumberErrorDataPktsDrops": cagwSequenceNumberErrorDataPktsDrops,
       "cagwFragmentedDataPktsDrops": cagwFragmentedDataPktsDrops,
       "cagwFramedRouteInserted": cagwFramedRouteInserted,
       "cagwFramedRouteInsertFailed": cagwFramedRouteInsertFailed,
       "cagwFramedRouteDeleted": cagwFramedRouteDeleted,
       "cagwServiceFlowProfileNotFound": cagwServiceFlowProfileNotFound,
       "cagwQosProfileNotFound": cagwQosProfileNotFound,
       "cagwClassifierProfileNotFound": cagwClassifierProfileNotFound,
       "cagwReceivedDataPkts": cagwReceivedDataPkts,
       "cagwReceivedDataBytes": cagwReceivedDataBytes,
       "cagwSentDataPkts": cagwSentDataPkts,
       "cagwSentDataBytes": cagwSentDataBytes,
       "cagwRejectedSessions": cagwRejectedSessions,
       "cagwRejectedFlows": cagwRejectedFlows,
       "cagwRejectedBaseStations": cagwRejectedBaseStations,
       "cagwSessionsDeletedByAgw": cagwSessionsDeletedByAgw,
       "cagwIpGreReceivedDataPkts": cagwIpGreReceivedDataPkts,
       "cagwIpGreReceivedDataBytes": cagwIpGreReceivedDataBytes,
       "cagwIpGreSentDataPkts": cagwIpGreSentDataPkts,
       "cagwIpGreSentDataBytes": cagwIpGreSentDataBytes,
       "cagwEthGreReceivedDataPkts": cagwEthGreReceivedDataPkts,
       "cagwEthGreReceivedDataBytes": cagwEthGreReceivedDataBytes,
       "cagwEthGreSentDataPkts": cagwEthGreSentDataPkts,
       "cagwEthGreSentDataBytes": cagwEthGreSentDataBytes,
       "cagwRejectedHosts": cagwRejectedHosts,
       "cagwAgedOutStaticHosts": cagwAgedOutStaticHosts,
       "cagwSuccessfulHandoff": cagwSuccessfulHandoff,
       "cagwFailedHandoff": cagwFailedHandoff,
       "cagwSuccessfulCMACKeyUpdate": cagwSuccessfulCMACKeyUpdate,
       "cagwFailedCMACKeyUpdate": cagwFailedCMACKeyUpdate,
       "cagwSuccessfulSecurityKeyExchange": cagwSuccessfulSecurityKeyExchange,
       "cagwFailedSecurityKeyExchange": cagwFailedSecurityKeyExchange,
       "cagwIpGreReceivedRedirectedPkts": cagwIpGreReceivedRedirectedPkts,
       "cagwIpGreReceivedRedirectedBytes": cagwIpGreReceivedRedirectedBytes,
       "cagwEthGreReceivedRedirectedPkts": cagwEthGreReceivedRedirectedPkts,
       "cagwEthGreReceivedRedirectedBytes": cagwEthGreReceivedRedirectedBytes,
       "cagwThrottlingOfPuntsDataPktsDrops": cagwThrottlingOfPuntsDataPktsDrops,
       "cagwLearningUpstreamDataPktsDrops": cagwLearningUpstreamDataPktsDrops,
       "cagwPuntedDataPkts": cagwPuntedDataPkts,
       "cagwRejectedSessionUnapprovedBs": cagwRejectedSessionUnapprovedBs,
       "cagwPktsDroppedStaticIpHostNotAllowed": cagwPktsDroppedStaticIpHostNotAllowed,
       "cagwPktsDroppedMulticastBroadcast": cagwPktsDroppedMulticastBroadcast,
       "cagwSlaProfileNotFound": cagwSlaProfileNotFound,
       "cagwPktsDroppedMipIncomplete": cagwPktsDroppedMipIncomplete,
       "cagwCreatedPmipEnabledSubs": cagwCreatedPmipEnabledSubs,
       "cagwDeletedPmipEnabledSubs": cagwDeletedPmipEnabledSubs,
       "cagwPktsDropPmipStaticIpHost": cagwPktsDropPmipStaticIpHost,
       "cagwIdleModeEntryMsBsInitiated": cagwIdleModeEntryMsBsInitiated,
       "cagwIdleModeEntryBwgInitiated": cagwIdleModeEntryBwgInitiated,
       "cagwIdleModeEntryFailures": cagwIdleModeEntryFailures,
       "cagwIdleModeExitMsBsInitiated": cagwIdleModeExitMsBsInitiated,
       "cagwIdleModeExitBwgInitiated": cagwIdleModeExitBwgInitiated,
       "cagwIdleModeExitFailures": cagwIdleModeExitFailures,
       "cagwIdleModeLocUpdtPgidChange": cagwIdleModeLocUpdtPgidChange,
       "cagwIdleModeLocUpdtPowerDown": cagwIdleModeLocUpdtPowerDown,
       "cagwIdleModeLocUpdtPeriodic": cagwIdleModeLocUpdtPeriodic,
       "cagwIdleModeLocUpdtFailures": cagwIdleModeLocUpdtFailures,
       "cagwIdleModePageAttemptsDwnlnkData": cagwIdleModePageAttemptsDwnlnkData,
       "cagwIdleModePageFailuresDwnlnkData": cagwIdleModePageFailuresDwnlnkData,
       "cagwIdleModePageAttemptsLocUpdt": cagwIdleModePageAttemptsLocUpdt,
       "cagwIdleModePageFailuresLocUpdt": cagwIdleModePageFailuresLocUpdt,
       "cagwIdleModeDirectedPagingSuccess": cagwIdleModeDirectedPagingSuccess,
       "cagwIdleModeDirectedPagingRetries": cagwIdleModeDirectedPagingRetries,
       "cagwIdleModeFloodPagingSuccess": cagwIdleModeFloodPagingSuccess,
       "cagwIdleModeFloodPagingRetries": cagwIdleModeFloodPagingRetries,
       "cagwPodRequestsRecv": cagwPodRequestsRecv,
       "cagwPodSuccessNotifsSent": cagwPodSuccessNotifsSent,
       "cagwPodFailureNotifsSent": cagwPodFailureNotifsSent,
       "cagwCoaReqRecv": cagwCoaReqRecv,
       "cagwCoaSuccessNotifsSent": cagwCoaSuccessNotifsSent,
       "cagwCoaFailureNotifsSent": cagwCoaFailureNotifsSent,
       "cagwHotlineUplinkPktDropAclDeny": cagwHotlineUplinkPktDropAclDeny,
       "cagwHotlineDownlinkPktDropAclDeny": cagwHotlineDownlinkPktDropAclDeny,
       "cagwUplinkPktDropUsrgrpAclDeny": cagwUplinkPktDropUsrgrpAclDeny,
       "cagwDownlinkPktDropUsrgrpAclDeny": cagwDownlinkPktDropUsrgrpAclDeny,
       "cagwDownlinkPktDropPagingAclDeny": cagwDownlinkPktDropPagingAclDeny,
       "cagwDhcpStatistics": cagwDhcpStatistics,
       "cagwDhcpStatisticsTable": cagwDhcpStatisticsTable,
       "cagwDhcpStatisticsEntry": cagwDhcpStatisticsEntry,
       "cagwDhcpDiscoverPackets": cagwDhcpDiscoverPackets,
       "cagwDhcpOfferPackets": cagwDhcpOfferPackets,
       "cagwDhcpRequestPackets": cagwDhcpRequestPackets,
       "cagwDhcpDeclinePackets": cagwDhcpDeclinePackets,
       "cagwDhcpAckPackets": cagwDhcpAckPackets,
       "cagwDhcpNakPackets": cagwDhcpNakPackets,
       "cagwDhcpReleasePackets": cagwDhcpReleasePackets,
       "cagwDhcpInformPackets": cagwDhcpInformPackets,
       "cagwDhcpLeaseQueryPackets": cagwDhcpLeaseQueryPackets,
       "cagwDhcpUnknownPackets": cagwDhcpUnknownPackets,
       "cagwDhcpProxyDiscoverPackets": cagwDhcpProxyDiscoverPackets,
       "cagwDhcpProxyOfferPackets": cagwDhcpProxyOfferPackets,
       "cagwDhcpProxyRequestPackets": cagwDhcpProxyRequestPackets,
       "cagwDhcpProxyDeclinePackets": cagwDhcpProxyDeclinePackets,
       "cagwDhcpProxyAckPackets": cagwDhcpProxyAckPackets,
       "cagwDhcpProxyNakPackets": cagwDhcpProxyNakPackets,
       "cagwDhcpProxyReleasePackets": cagwDhcpProxyReleasePackets,
       "cagwDhcpProxyInformPackets": cagwDhcpProxyInformPackets,
       "cagwDhcpProxyLeaseQueryPackets": cagwDhcpProxyLeaseQueryPackets,
       "cagwDhcpProxyUnknownPackets": cagwDhcpProxyUnknownPackets,
       "cagwMessageStatistics": cagwMessageStatistics,
       "cagwMsgTable": cagwMsgTable,
       "cagwMsgEntry": cagwMsgEntry,
       "cagwMsgType": cagwMsgType,
       "cagwMsgSent": cagwMsgSent,
       "cagwMsgReceived": cagwMsgReceived,
       "cagwMsgResent": cagwMsgResent,
       "cagwUserGrpStatistics": cagwUserGrpStatistics,
       "cagwUserGrpTable": cagwUserGrpTable,
       "cagwUserGrpEntry": cagwUserGrpEntry,
       "cagwUserGrpDomainName": cagwUserGrpDomainName,
       "cagwUserGrpServiceMode": cagwUserGrpServiceMode,
       "cagwUserGrpCreatedSessions": cagwUserGrpCreatedSessions,
       "cagwUserGrpDeletedSessions": cagwUserGrpDeletedSessions,
       "cagwUserGrpCurrentSessions": cagwUserGrpCurrentSessions,
       "cagwUserGrpCreatedFlows": cagwUserGrpCreatedFlows,
       "cagwUserGrpDeletedFlows": cagwUserGrpDeletedFlows,
       "cagwUserGrpCurrentFlows": cagwUserGrpCurrentFlows,
       "cagwUserGrpPacketsSent": cagwUserGrpPacketsSent,
       "cagwUserGrpBytesSent": cagwUserGrpBytesSent,
       "cagwUserGrpPacketsReceived": cagwUserGrpPacketsReceived,
       "cagwUserGrpBytesReceived": cagwUserGrpBytesReceived,
       "cagwUserGrpInvalidSourcePacketsDrops": cagwUserGrpInvalidSourcePacketsDrops,
       "cagwUserGrpInvalidSourceBytesDrops": cagwUserGrpInvalidSourceBytesDrops,
       "cagwUserGrpIpGrePacketsSent": cagwUserGrpIpGrePacketsSent,
       "cagwUserGrpIpGreBytesSent": cagwUserGrpIpGreBytesSent,
       "cagwUserGrpIpGrePacketsReceived": cagwUserGrpIpGrePacketsReceived,
       "cagwUserGrpIpGreBytesReceived": cagwUserGrpIpGreBytesReceived,
       "cagwUserGrpEthGrePacketsSent": cagwUserGrpEthGrePacketsSent,
       "cagwUserGrpEthGreBytesSent": cagwUserGrpEthGreBytesSent,
       "cagwUserGrpEthGrePacketsReceived": cagwUserGrpEthGrePacketsReceived,
       "cagwUserGrpEthGreBytesReceived": cagwUserGrpEthGreBytesReceived,
       "cagwUserGrpOverwritten": cagwUserGrpOverwritten,
       "cagwUserGrpPodReqRecv": cagwUserGrpPodReqRecv,
       "cagwUserGrpPodSuccessNotifsSent": cagwUserGrpPodSuccessNotifsSent,
       "cagwUserGrpPodFailureNotifsSent": cagwUserGrpPodFailureNotifsSent,
       "cagwUserGrpCoaReqRecv": cagwUserGrpCoaReqRecv,
       "cagwUserGrpCoaSuccessNotifsSent": cagwUserGrpCoaSuccessNotifsSent,
       "cagwUserGrpCoaFailureNotifsSent": cagwUserGrpCoaFailureNotifsSent,
       "cagwUserGrpRejSession": cagwUserGrpRejSession,
       "cagwPathStatistics": cagwPathStatistics,
       "cagwPathTable": cagwPathTable,
       "cagwPathEntry": cagwPathEntry,
       "cagwPathRemoteIpType": cagwPathRemoteIpType,
       "cagwPathRemoteIp": cagwPathRemoteIp,
       "cagwPathType": cagwPathType,
       "cagwPathLocalIpType": cagwPathLocalIpType,
       "cagwPathLocalIp": cagwPathLocalIp,
       "cagwPathCurrentSessions": cagwPathCurrentSessions,
       "cagwPathCurrentFlows": cagwPathCurrentFlows,
       "cagwPathPacketsSent": cagwPathPacketsSent,
       "cagwPathBytesSent": cagwPathBytesSent,
       "cagwPathPacketsReceived": cagwPathPacketsReceived,
       "cagwPathBytesReceived": cagwPathBytesReceived,
       "cagwPathRev1Table": cagwPathRev1Table,
       "cagwPathRev1Entry": cagwPathRev1Entry,
       "cagwPathTypeRev1": cagwPathTypeRev1,
       "cagwPathRemoteIpTypeRev1": cagwPathRemoteIpTypeRev1,
       "cagwPathRemoteIpRev1": cagwPathRemoteIpRev1,
       "cagwPathLocalIpTypeRev1": cagwPathLocalIpTypeRev1,
       "cagwPathLocalIpRev1": cagwPathLocalIpRev1,
       "cagwPathCurrentSessionsRev1": cagwPathCurrentSessionsRev1,
       "cagwPathCurrentFlowsRev1": cagwPathCurrentFlowsRev1,
       "cagwPathIpGrePacketsSentRev1": cagwPathIpGrePacketsSentRev1,
       "cagwPathIpGreBytesSentRev1": cagwPathIpGreBytesSentRev1,
       "cagwPathIpGrePacketsReceivedRev1": cagwPathIpGrePacketsReceivedRev1,
       "cagwPathIpGreBytesReceivedRev1": cagwPathIpGreBytesReceivedRev1,
       "cagwPathEthGrePacketsSentRev1": cagwPathEthGrePacketsSentRev1,
       "cagwPathEthGreBytesSentRev1": cagwPathEthGreBytesSentRev1,
       "cagwPathEthGrePacketsReceivedRev1": cagwPathEthGrePacketsReceivedRev1,
       "cagwPathEthGreBytesReceivedRev1": cagwPathEthGreBytesReceivedRev1,
       "cagwArpStatistics": cagwArpStatistics,
       "cagwArpStatisticsTable": cagwArpStatisticsTable,
       "cagwArpStatisticsEntry": cagwArpStatisticsEntry,
       "cagwArpReqReceived": cagwArpReqReceived,
       "cagwArpReplySent": cagwArpReplySent,
       "cagwArpPacketsDropped": cagwArpPacketsDropped,
       "cagwNotifMgmt": cagwNotifMgmt,
       "cagwNotifEnabled": cagwNotifEnabled,
       "cagwNotifSeverityLevel": cagwNotifSeverityLevel,
       "cagwRepeatNotifInterval": cagwRepeatNotifInterval,
       "cagwGeneratedNotifs": cagwGeneratedNotifs,
       "cagwIgnoredNotifs": cagwIgnoredNotifs,
       "cagwServiceNotifEnabled": cagwServiceNotifEnabled,
       "cagwServiceNotifSeverity": cagwServiceNotifSeverity,
       "cagwGeneratedServiceNotifs": cagwGeneratedServiceNotifs,
       "cagwIgnoredServiceNotifs": cagwIgnoredServiceNotifs,
       "cagwMaxBaseStationExceededNotifEnabled": cagwMaxBaseStationExceededNotifEnabled,
       "cagwMaxBaseStationExceededNotifSeverity": cagwMaxBaseStationExceededNotifSeverity,
       "cagwMaxBaseStationExceededNotifThreshold": cagwMaxBaseStationExceededNotifThreshold,
       "cagwGeneratedMaxBsNotifs": cagwGeneratedMaxBsNotifs,
       "cagwIgnoredMaxBsNotifs": cagwIgnoredMaxBsNotifs,
       "cagwMaxSubscribersExceededNotifEnabled": cagwMaxSubscribersExceededNotifEnabled,
       "cagwMaxSubscribersExceededNotifSeverity": cagwMaxSubscribersExceededNotifSeverity,
       "cagwMaxSubscribersExceededNotifThreshold": cagwMaxSubscribersExceededNotifThreshold,
       "cagwGeneratedMaxSubscNotifs": cagwGeneratedMaxSubscNotifs,
       "cagwIgnoredMaxSubscNotifs": cagwIgnoredMaxSubscNotifs,
       "cagwNotifInfo": cagwNotifInfo,
       "cagwImpactedIpType": cagwImpactedIpType,
       "cagwImpactedIp": cagwImpactedIp,
       "cagwImpactedReason": cagwImpactedReason,
       "cagwImpactedInfo": cagwImpactedInfo,
       "ciscoAgwMIBConform": ciscoAgwMIBConform,
       "ciscoAgwMIBCompliances": ciscoAgwMIBCompliances,
       "ciscoAgwMIBCompliance": ciscoAgwMIBCompliance,
       "ciscoAgwMIBComplianceRev1": ciscoAgwMIBComplianceRev1,
       "ciscoAgwMIBComplianceRev2": ciscoAgwMIBComplianceRev2,
       "ciscoAgwMIBComplianceRev3": ciscoAgwMIBComplianceRev3,
       "ciscoAgwMIBGroups": ciscoAgwMIBGroups,
       "cagwInstanceGroup": cagwInstanceGroup,
       "cagwStateGroup": cagwStateGroup,
       "cagwGlobalStatisticsGroup": cagwGlobalStatisticsGroup,
       "cagwDhcpStatisticsGroup": cagwDhcpStatisticsGroup,
       "cagwMessageStatisticsGroup": cagwMessageStatisticsGroup,
       "cagwUserGrpGroup": cagwUserGrpGroup,
       "cagwPathGroup": cagwPathGroup,
       "cagwNotifInfoGroup": cagwNotifInfoGroup,
       "cagwNotifMgmtGroup": cagwNotifMgmtGroup,
       "cagwNotifGroup": cagwNotifGroup,
       "cagwGlobalStatisticsGroupRev1": cagwGlobalStatisticsGroupRev1,
       "cagwUserGrpGroupRev1": cagwUserGrpGroupRev1,
       "cagwPathGroupRev1": cagwPathGroupRev1,
       "cagwArpStatisticsGroup": cagwArpStatisticsGroup,
       "cagwStateGroupSup1": cagwStateGroupSup1,
       "cagwGlobalStatisticsGroupRev2": cagwGlobalStatisticsGroupRev2,
       "cagwUserGrpGroupRev1Sup1": cagwUserGrpGroupRev1Sup1,
       "cagwStateGroupSup2": cagwStateGroupSup2,
       "cagwUserGrpGroupRev1Sup2": cagwUserGrpGroupRev1Sup2,
       "cagwGlobalStatisticsGroupRev2Sup1": cagwGlobalStatisticsGroupRev2Sup1,
       "cagwDhcpProxyStatsGroup": cagwDhcpProxyStatsGroup}
)
