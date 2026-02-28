# SNMP MIB module (CISCO-RSRB-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RSRB-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:00:56 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoRsrbMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 29)
)
if mibBuilder.loadTexts:
    ciscoRsrbMIB.setRevisions(
        ("1995-08-21 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoRsrbMIB.setLastUpdated("9508210000Z")
if mibBuilder.loadTexts:
    ciscoRsrbMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRsrbMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoRsrbMIB.setDescription("This is the MIB module for objects used to manage RSRB. Overview of remote source-route bridging (RSRB) management and MIB MIB description The RSRB MIB will include the following managed entities: 1) Virtual Rings 2) Remote Peers 3) Associated Token Rings The goal of this MIB to to allow a management stations to display the attributes of the local-remote RSRB peer relationship. The following example configuration will show how the RSRB MIB can be used to manage RSRB. == Token Ring == CISCO A == IP Network/ == CISCO B == Token Ring Virtual Ring Both CISCO A and CISCO B are RSRB peers, having the same virtual ring number. In this example information will be gatherered from CISCO A (the local peer), and CISCO B is considered to be CISCO A's remote peer. The first table is the virtual ring table. There is one entry for each RSRB virtual ring the router is defined on. The fields included in this table include * the virtual ring number, or index * the IP address used by the router * the maximum outbound queue size for each RSRB remote peer In this example the table has a single entry since CISCO A only belongs to one RSRB virtual ring. The next table is for each remote peer in the virtual ring. There can be multiple RSRB remote peers. The remote peer information includes: * an internally generated (not configured) index into the table * the type of data encapsulation with the remote peer * identification of how to get to the remote peer; either an IP address or an interface index, depending upon the encapsulation type * the state of the remote peer * various statistics (bytes and packets sent and received, explorers generated, outbound queue size, and packets dropped * whether local acknowledgment is used with the remote peer * the RSRB version of the peer In this example there would be just one remote peer table entry, for CISCO B. The last table is for the real local and remote token rings associated with the RSRB virtual ring, that this router has either had configured or learned about dynamically. The ring information includes: * the token ring number (index) * the bridge number connecting the real ring to the virtual ring * the ring entry type * the local or remote routers mac address on the interface to the ring * the local router's interface index, or the remote router's IP address, depending on if this is a local or remote ring * number of packets forwarded by the local router onto this ring In this example CISCO A would have two ring entries: one for the local ring it is connected to, and one for the ring CISCO B is a part of. A management application can construct a virtual ring view either by collecting MIB information from all routers and grouping those in the same virtual ring together, or beginning with a particular router or routers, and collecting MIB information about other peer routers. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_RsrbObjects_ObjectIdentity = ObjectIdentity
rsrbObjects = _RsrbObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1)
)
_RsrbVirtualRings_ObjectIdentity = ObjectIdentity
rsrbVirtualRings = _RsrbVirtualRings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 1)
)
_RsrbVirtRingTable_Object = MibTable
rsrbVirtRingTable = _RsrbVirtRingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 1, 1)
)
if mibBuilder.loadTexts:
    rsrbVirtRingTable.setStatus("current")
if mibBuilder.loadTexts:
    rsrbVirtRingTable.setDescription("Table of virtual rings in the router.")
_RsrbVirtRingEntry_Object = MibTableRow
rsrbVirtRingEntry = _RsrbVirtRingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 1, 1, 1)
)
rsrbVirtRingEntry.setIndexNames(
    (0, "CISCO-RSRB-MIB", "rsrbVirtRingIndex"),
)
if mibBuilder.loadTexts:
    rsrbVirtRingEntry.setStatus("current")
if mibBuilder.loadTexts:
    rsrbVirtRingEntry.setDescription("Configuration values for a virtual ring. ")


class _RsrbVirtRingIndex_Type(Integer32):
    """Custom type rsrbVirtRingIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_RsrbVirtRingIndex_Type.__name__ = "Integer32"
_RsrbVirtRingIndex_Object = MibTableColumn
rsrbVirtRingIndex = _RsrbVirtRingIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 1, 1, 1, 1),
    _RsrbVirtRingIndex_Type()
)
rsrbVirtRingIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rsrbVirtRingIndex.setStatus("current")
if mibBuilder.loadTexts:
    rsrbVirtRingIndex.setDescription("The configured number of the virtual ring in which this peer is participating.")
_RsrbVirtRingIPAddr_Type = IpAddress
_RsrbVirtRingIPAddr_Object = MibTableColumn
rsrbVirtRingIPAddr = _RsrbVirtRingIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 1, 1, 1, 2),
    _RsrbVirtRingIPAddr_Type()
)
rsrbVirtRingIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbVirtRingIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsrbVirtRingIPAddr.setDescription("The IP address configured for this RSRB local peer.")
_RsrbVirtRingMaxTcpQSize_Type = Integer32
_RsrbVirtRingMaxTcpQSize_Object = MibTableColumn
rsrbVirtRingMaxTcpQSize = _RsrbVirtRingMaxTcpQSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 1, 1, 1, 3),
    _RsrbVirtRingMaxTcpQSize_Type()
)
rsrbVirtRingMaxTcpQSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbVirtRingMaxTcpQSize.setStatus("current")
if mibBuilder.loadTexts:
    rsrbVirtRingMaxTcpQSize.setDescription("The maximum number of packets that can be held in any single outbound TCP queue to a remote peer before packets are discarded. This value indicates the configured or default value.")
_RsrbRemotePeers_ObjectIdentity = ObjectIdentity
rsrbRemotePeers = _RsrbRemotePeers_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2)
)
_RsrbRemotePeerTable_Object = MibTable
rsrbRemotePeerTable = _RsrbRemotePeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1)
)
if mibBuilder.loadTexts:
    rsrbRemotePeerTable.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerTable.setDescription("Table of RSRB remote peers for a virtual ring.")
_RsrbRemotePeerEntry_Object = MibTableRow
rsrbRemotePeerEntry = _RsrbRemotePeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1)
)
rsrbRemotePeerEntry.setIndexNames(
    (0, "CISCO-RSRB-MIB", "rsrbVirtRingIndex"),
    (0, "CISCO-RSRB-MIB", "rsrbRemotePeerIndex"),
)
if mibBuilder.loadTexts:
    rsrbRemotePeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerEntry.setDescription("Configuration and status information of a remote RSRB peer. ")


class _RsrbRemotePeerIndex_Type(Integer32):
    """Custom type rsrbRemotePeerIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_RsrbRemotePeerIndex_Type.__name__ = "Integer32"
_RsrbRemotePeerIndex_Object = MibTableColumn
rsrbRemotePeerIndex = _RsrbRemotePeerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 1),
    _RsrbRemotePeerIndex_Type()
)
rsrbRemotePeerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rsrbRemotePeerIndex.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerIndex.setDescription("An arbitrary index that uniquely identifies a remote peer within a virtual ring.")


class _RsrbRemotePeerEncapsulation_Type(Integer32):
    """Custom type rsrbRemotePeerEncapsulation based on Integer32"""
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
        *(("tcp", 1),
          ("serial", 2),
          ("lan", 3),
          ("fst", 4),
          ("frameRelay", 5))
    )


_RsrbRemotePeerEncapsulation_Type.__name__ = "Integer32"
_RsrbRemotePeerEncapsulation_Object = MibTableColumn
rsrbRemotePeerEncapsulation = _RsrbRemotePeerEncapsulation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 2),
    _RsrbRemotePeerEncapsulation_Type()
)
rsrbRemotePeerEncapsulation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerEncapsulation.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerEncapsulation.setDescription("How traffic is encapsulated for RSRB: tcp = IP datagrams over a TCP connection serial = point-to-point (serial) direct encapsulation lan = direct encapsulation over a LAN fst = IP datagrams over a Fast Sequenced Transport connection frameRelay = direct encapsulation over frame relay")
_RsrbRemotePeerIPAddr_Type = IpAddress
_RsrbRemotePeerIPAddr_Object = MibTableColumn
rsrbRemotePeerIPAddr = _RsrbRemotePeerIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 3),
    _RsrbRemotePeerIPAddr_Type()
)
rsrbRemotePeerIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerIPAddr.setDescription("The IP address used by the RSRB remote peer. This field is meaningful only for TCP and FST encapsulation. For other encapsulation types 0.0.0.0 is returned.")
_RsrbRemotePeerLocalIfIndex_Type = InterfaceIndex
_RsrbRemotePeerLocalIfIndex_Object = MibTableColumn
rsrbRemotePeerLocalIfIndex = _RsrbRemotePeerLocalIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 4),
    _RsrbRemotePeerLocalIfIndex_Type()
)
rsrbRemotePeerLocalIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerLocalIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerLocalIfIndex.setDescription("Local interface index value to the RSRB remote peer. Same value as used for accessing the Interface MIB for the same interface. This field is meaningful only for serial, LAN and frame relay encapsulation. For other encapsulation types 0 is returned.")


class _RsrbRemotePeerState_Type(Integer32):
    """Custom type rsrbRemotePeerState based on Integer32"""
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
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("dead", 1),
          ("closed", 2),
          ("opening", 3),
          ("openWaitXport", 4),
          ("waitRemoteRsp", 5),
          ("remoteResponded", 6),
          ("remoteOpened", 7),
          ("draining", 8),
          ("connected", 9))
    )


_RsrbRemotePeerState_Type.__name__ = "Integer32"
_RsrbRemotePeerState_Object = MibTableColumn
rsrbRemotePeerState = _RsrbRemotePeerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 5),
    _RsrbRemotePeerState_Type()
)
rsrbRemotePeerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerState.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerState.setDescription("Current state of the RSRB session with the remote peer.")
_RsrbRemotePeerPacketsRx_Type = Counter32
_RsrbRemotePeerPacketsRx_Object = MibTableColumn
rsrbRemotePeerPacketsRx = _RsrbRemotePeerPacketsRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 6),
    _RsrbRemotePeerPacketsRx_Type()
)
rsrbRemotePeerPacketsRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerPacketsRx.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerPacketsRx.setDescription("Number of packets received from remote peer.")
_RsrbRemotePeerPacketsTx_Type = Counter32
_RsrbRemotePeerPacketsTx_Object = MibTableColumn
rsrbRemotePeerPacketsTx = _RsrbRemotePeerPacketsTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 7),
    _RsrbRemotePeerPacketsTx_Type()
)
rsrbRemotePeerPacketsTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerPacketsTx.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerPacketsTx.setDescription("Number of packets transmitted to remote peer.")
_RsrbRemotePeerBytesRx_Type = Counter32
_RsrbRemotePeerBytesRx_Object = MibTableColumn
rsrbRemotePeerBytesRx = _RsrbRemotePeerBytesRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 8),
    _RsrbRemotePeerBytesRx_Type()
)
rsrbRemotePeerBytesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerBytesRx.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerBytesRx.setDescription("Number of bytes received from remote peer.")
_RsrbRemotePeerBytesTx_Type = Counter32
_RsrbRemotePeerBytesTx_Object = MibTableColumn
rsrbRemotePeerBytesTx = _RsrbRemotePeerBytesTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 9),
    _RsrbRemotePeerBytesTx_Type()
)
rsrbRemotePeerBytesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerBytesTx.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerBytesTx.setDescription("Number of bytes transmitted to remote peer.")
_RsrbRemotePeerExplorersRx_Type = Counter32
_RsrbRemotePeerExplorersRx_Object = MibTableColumn
rsrbRemotePeerExplorersRx = _RsrbRemotePeerExplorersRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 10),
    _RsrbRemotePeerExplorersRx_Type()
)
rsrbRemotePeerExplorersRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerExplorersRx.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerExplorersRx.setDescription("Number of explorer packets received from the remote peer.")
_RsrbRemotePeerTcpQueue_Type = Gauge32
_RsrbRemotePeerTcpQueue_Object = MibTableColumn
rsrbRemotePeerTcpQueue = _RsrbRemotePeerTcpQueue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 11),
    _RsrbRemotePeerTcpQueue_Type()
)
rsrbRemotePeerTcpQueue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerTcpQueue.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerTcpQueue.setDescription("Number of packets being held by the local router in the TCP output queue to the remote peer.")
_RsrbRemotePeerDrops_Type = Counter32
_RsrbRemotePeerDrops_Object = MibTableColumn
rsrbRemotePeerDrops = _RsrbRemotePeerDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 12),
    _RsrbRemotePeerDrops_Type()
)
rsrbRemotePeerDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerDrops.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerDrops.setDescription("Number of received packets discarded by the local router. The reasons for packets being dropped include, but are not limited to, problems with the configuration, queue overflow, and protocol errors.")
_RsrbRemotePeerLocalAck_Type = TruthValue
_RsrbRemotePeerLocalAck_Object = MibTableColumn
rsrbRemotePeerLocalAck = _RsrbRemotePeerLocalAck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 13),
    _RsrbRemotePeerLocalAck_Type()
)
rsrbRemotePeerLocalAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerLocalAck.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerLocalAck.setDescription("Indicates if local acknowledgment is used for the sessions going to the remote peer. TRUE -> local acknowledgment is used FALSE -> local acknowledgment is not used")
_RsrbRemotePeerVersion_Type = Integer32
_RsrbRemotePeerVersion_Object = MibTableColumn
rsrbRemotePeerVersion = _RsrbRemotePeerVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 2, 1, 1, 14),
    _RsrbRemotePeerVersion_Type()
)
rsrbRemotePeerVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRemotePeerVersion.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerVersion.setDescription("The version of RSRB used between local and remote peer. Generally peers can communicate if they are within one version of each other. The value returned is the lower version of the two peers.")
_RsrbPhysicalRings_ObjectIdentity = ObjectIdentity
rsrbPhysicalRings = _RsrbPhysicalRings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3)
)
_RsrbRingTable_Object = MibTable
rsrbRingTable = _RsrbRingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3, 1)
)
if mibBuilder.loadTexts:
    rsrbRingTable.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingTable.setDescription("Table of local and remote rings associated with a virtual ring.")
_RsrbRingEntry_Object = MibTableRow
rsrbRingEntry = _RsrbRingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3, 1, 1)
)
rsrbRingEntry.setIndexNames(
    (0, "CISCO-RSRB-MIB", "rsrbVirtRingIndex"),
    (0, "CISCO-RSRB-MIB", "rsrbRingIndex"),
)
if mibBuilder.loadTexts:
    rsrbRingEntry.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingEntry.setDescription("A ring described by a unique ring number within the bridged token ring network, and the virtual ring which it is associated with.")


class _RsrbRingIndex_Type(Integer32):
    """Custom type rsrbRingIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_RsrbRingIndex_Type.__name__ = "Integer32"
_RsrbRingIndex_Object = MibTableColumn
rsrbRingIndex = _RsrbRingIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3, 1, 1, 1),
    _RsrbRingIndex_Type()
)
rsrbRingIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rsrbRingIndex.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingIndex.setDescription("The configured ring number that uniquely identifies this network segment or ring within the bridged token ring network.")
_RsrbRingBridge_Type = Integer32
_RsrbRingBridge_Object = MibTableColumn
rsrbRingBridge = _RsrbRingBridge_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3, 1, 1, 2),
    _RsrbRingBridge_Type()
)
rsrbRingBridge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRingBridge.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingBridge.setDescription("The configured number of the bridge that connects this entry's ring to the virtual ring.")
_RsrbRingLocal_Type = TruthValue
_RsrbRingLocal_Object = MibTableColumn
rsrbRingLocal = _RsrbRingLocal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3, 1, 1, 3),
    _RsrbRingLocal_Type()
)
rsrbRingLocal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRingLocal.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingLocal.setDescription("Indicates if the entry represents a local or remote ring. TRUE indicates a local ring. FALSE indicates a remote ring.")


class _RsrbRingType_Type(Integer32):
    """Custom type rsrbRingType based on Integer32"""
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
        *(("static", 1),
          ("dynamic", 2),
          ("sdllc", 3),
          ("qllc", 4),
          ("virtual", 5))
    )


_RsrbRingType_Type.__name__ = "Integer32"
_RsrbRingType_Object = MibTableColumn
rsrbRingType = _RsrbRingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3, 1, 1, 4),
    _RsrbRingType_Type()
)
rsrbRingType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRingType.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingType.setDescription("The ring type.")
_RsrbRingMacAddr_Type = MacAddress
_RsrbRingMacAddr_Object = MibTableColumn
rsrbRingMacAddr = _RsrbRingMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3, 1, 1, 5),
    _RsrbRingMacAddr_Type()
)
rsrbRingMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRingMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingMacAddr.setDescription("The mac address of either the local router's interface to the ring for local ring entries, or the remote peer's interface to the ring for remote ring entries. Not valid for entry types remote SDLLC and QLLC; for these type '00 00 00 00 00 00' will be returned.")
_RsrbRingLocalIfIndex_Type = InterfaceIndex
_RsrbRingLocalIfIndex_Object = MibTableColumn
rsrbRingLocalIfIndex = _RsrbRingLocalIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3, 1, 1, 6),
    _RsrbRingLocalIfIndex_Type()
)
rsrbRingLocalIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRingLocalIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingLocalIfIndex.setDescription("For local ring entries, the local interface into the ring. This is the same value as used for accessing the Interface MIB for the same interface. Not meaningful for remote ring entries; for these types 0 will be returned.")
_RsrbRingRemoteIpAddress_Type = IpAddress
_RsrbRingRemoteIpAddress_Object = MibTableColumn
rsrbRingRemoteIpAddress = _RsrbRingRemoteIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3, 1, 1, 7),
    _RsrbRingRemoteIpAddress_Type()
)
rsrbRingRemoteIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRingRemoteIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingRemoteIpAddress.setDescription("For remote ring entries, the IP address of the remote RSRB peer. Not meaningful for local ring entries, and so 0.0.0.0 will be returned.")
_RsrbRingNbrPacketsFwd_Type = Counter32
_RsrbRingNbrPacketsFwd_Object = MibTableColumn
rsrbRingNbrPacketsFwd = _RsrbRingNbrPacketsFwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 1, 3, 1, 1, 8),
    _RsrbRingNbrPacketsFwd_Type()
)
rsrbRingNbrPacketsFwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsrbRingNbrPacketsFwd.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingNbrPacketsFwd.setDescription("The number of packets forwarded by the local router onto this ring.")
_RsrbNotificationPrefix_ObjectIdentity = ObjectIdentity
rsrbNotificationPrefix = _RsrbNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 2)
)
_RsrbNotifications_ObjectIdentity = ObjectIdentity
rsrbNotifications = _RsrbNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 2, 0)
)
_RsrbMibConformance_ObjectIdentity = ObjectIdentity
rsrbMibConformance = _RsrbMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 3)
)
_RsrbMibCompliances_ObjectIdentity = ObjectIdentity
rsrbMibCompliances = _RsrbMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 3, 1)
)
_RsrbMibGroups_ObjectIdentity = ObjectIdentity
rsrbMibGroups = _RsrbMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 3, 2)
)

# Managed Objects groups

rsrbVirtRingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 3, 2, 1)
)
rsrbVirtRingGroup.setObjects(
      *(("CISCO-RSRB-MIB", "rsrbVirtRingIPAddr"),
        ("CISCO-RSRB-MIB", "rsrbVirtRingMaxTcpQSize"))
)
if mibBuilder.loadTexts:
    rsrbVirtRingGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsrbVirtRingGroup.setDescription("A collection of objects providing configuration capability.")

rsrbRemotePeerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 3, 2, 2)
)
rsrbRemotePeerGroup.setObjects(
      *(("CISCO-RSRB-MIB", "rsrbRemotePeerEncapsulation"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerIPAddr"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerLocalIfIndex"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerState"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerPacketsRx"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerPacketsTx"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerBytesRx"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerBytesTx"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerExplorersRx"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerTcpQueue"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerDrops"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerLocalAck"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerVersion"))
)
if mibBuilder.loadTexts:
    rsrbRemotePeerGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRemotePeerGroup.setDescription("A collection of objects providing operational control capability.")

rsrbRingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 3, 2, 3)
)
rsrbRingGroup.setObjects(
      *(("CISCO-RSRB-MIB", "rsrbRingBridge"),
        ("CISCO-RSRB-MIB", "rsrbRingLocal"),
        ("CISCO-RSRB-MIB", "rsrbRingType"),
        ("CISCO-RSRB-MIB", "rsrbRingMacAddr"),
        ("CISCO-RSRB-MIB", "rsrbRingLocalIfIndex"),
        ("CISCO-RSRB-MIB", "rsrbRingRemoteIpAddress"),
        ("CISCO-RSRB-MIB", "rsrbRingNbrPacketsFwd"))
)
if mibBuilder.loadTexts:
    rsrbRingGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsrbRingGroup.setDescription("A collection of objects providing operational control capability.")


# Notification objects

rsrbPeerStateChangeNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 2, 0, 1)
)
rsrbPeerStateChangeNotification.setObjects(
    ("CISCO-RSRB-MIB", "rsrbRemotePeerState")
)
if mibBuilder.loadTexts:
    rsrbPeerStateChangeNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rsrbPeerStateChangeNotification.setDescription("This trap indicates that the state of an RSRB remote peer has transitioned to active (psConnected) or inactive (psDead or psClosed).")


# Notifications groups


# Agent capabilities


# Module compliance

rsrbMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 29, 3, 1, 1)
)
rsrbMibCompliance.setObjects(
      *(("CISCO-RSRB-MIB", "rsrbVirtRingGroup"),
        ("CISCO-RSRB-MIB", "rsrbRemotePeerGroup"),
        ("CISCO-RSRB-MIB", "rsrbRingGroup"))
)
if mibBuilder.loadTexts:
    rsrbMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rsrbMibCompliance.setDescription("The compliance statement for rsrb.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RSRB-MIB",
    **{"ciscoRsrbMIB": ciscoRsrbMIB,
       "rsrbObjects": rsrbObjects,
       "rsrbVirtualRings": rsrbVirtualRings,
       "rsrbVirtRingTable": rsrbVirtRingTable,
       "rsrbVirtRingEntry": rsrbVirtRingEntry,
       "rsrbVirtRingIndex": rsrbVirtRingIndex,
       "rsrbVirtRingIPAddr": rsrbVirtRingIPAddr,
       "rsrbVirtRingMaxTcpQSize": rsrbVirtRingMaxTcpQSize,
       "rsrbRemotePeers": rsrbRemotePeers,
       "rsrbRemotePeerTable": rsrbRemotePeerTable,
       "rsrbRemotePeerEntry": rsrbRemotePeerEntry,
       "rsrbRemotePeerIndex": rsrbRemotePeerIndex,
       "rsrbRemotePeerEncapsulation": rsrbRemotePeerEncapsulation,
       "rsrbRemotePeerIPAddr": rsrbRemotePeerIPAddr,
       "rsrbRemotePeerLocalIfIndex": rsrbRemotePeerLocalIfIndex,
       "rsrbRemotePeerState": rsrbRemotePeerState,
       "rsrbRemotePeerPacketsRx": rsrbRemotePeerPacketsRx,
       "rsrbRemotePeerPacketsTx": rsrbRemotePeerPacketsTx,
       "rsrbRemotePeerBytesRx": rsrbRemotePeerBytesRx,
       "rsrbRemotePeerBytesTx": rsrbRemotePeerBytesTx,
       "rsrbRemotePeerExplorersRx": rsrbRemotePeerExplorersRx,
       "rsrbRemotePeerTcpQueue": rsrbRemotePeerTcpQueue,
       "rsrbRemotePeerDrops": rsrbRemotePeerDrops,
       "rsrbRemotePeerLocalAck": rsrbRemotePeerLocalAck,
       "rsrbRemotePeerVersion": rsrbRemotePeerVersion,
       "rsrbPhysicalRings": rsrbPhysicalRings,
       "rsrbRingTable": rsrbRingTable,
       "rsrbRingEntry": rsrbRingEntry,
       "rsrbRingIndex": rsrbRingIndex,
       "rsrbRingBridge": rsrbRingBridge,
       "rsrbRingLocal": rsrbRingLocal,
       "rsrbRingType": rsrbRingType,
       "rsrbRingMacAddr": rsrbRingMacAddr,
       "rsrbRingLocalIfIndex": rsrbRingLocalIfIndex,
       "rsrbRingRemoteIpAddress": rsrbRingRemoteIpAddress,
       "rsrbRingNbrPacketsFwd": rsrbRingNbrPacketsFwd,
       "rsrbNotificationPrefix": rsrbNotificationPrefix,
       "rsrbNotifications": rsrbNotifications,
       "rsrbPeerStateChangeNotification": rsrbPeerStateChangeNotification,
       "rsrbMibConformance": rsrbMibConformance,
       "rsrbMibCompliances": rsrbMibCompliances,
       "rsrbMibCompliance": rsrbMibCompliance,
       "rsrbMibGroups": rsrbMibGroups,
       "rsrbVirtRingGroup": rsrbVirtRingGroup,
       "rsrbRemotePeerGroup": rsrbRemotePeerGroup,
       "rsrbRingGroup": rsrbRingGroup}
)
