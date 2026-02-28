# SNMP MIB module (ALTIGA-PPTP-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-PPTP-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:02 2026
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

(alPptpMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alPptpMibModule")

(alPptpGroup,
 alStatsPptp) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alPptpGroup",
    "alStatsPptp")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

altigaPptpStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 10, 2)
)
if mibBuilder.loadTexts:
    altigaPptpStatsMibModule.setRevisions(
        ("2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaPptpStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaPptpStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaPptpStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaPptpStatsMibModule.setDescription("The Altiga PPTP Statistics MIB models counters and objects that are of management interest for PPTP tunnels. Acronyms The following acronyms are used in this document: MIB: Management Information Base PPTP: Point-to-Point Tunneling Protocol ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaPptpStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaPptpStatsMibConformance = _AltigaPptpStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 10, 2, 1)
)
_AltigaPptpStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaPptpStatsMibCompliances = _AltigaPptpStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 10, 2, 1, 1)
)
_AlStatsPptpGlobal_ObjectIdentity = ObjectIdentity
alStatsPptpGlobal = _AlStatsPptpGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1)
)


class _AlPptpStatsLocalProtVers_Type(OctetString):
    """Custom type alPptpStatsLocalProtVers based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_AlPptpStatsLocalProtVers_Type.__name__ = "OctetString"
_AlPptpStatsLocalProtVers_Object = MibScalar
alPptpStatsLocalProtVers = _AlPptpStatsLocalProtVers_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 1),
    _AlPptpStatsLocalProtVers_Type()
)
alPptpStatsLocalProtVers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsLocalProtVers.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsLocalProtVers.setDescription("This object describes the protocol version and revision of the local implementation. The first octet contains the protocol version. The second octet contains the protocol revision.")


class _AlPptpStatsLocalFraming_Type(Integer32):
    """Custom type alPptpStatsLocalFraming based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3),
    )


_AlPptpStatsLocalFraming_Type.__name__ = "Integer32"
_AlPptpStatsLocalFraming_Object = MibScalar
alPptpStatsLocalFraming = _AlPptpStatsLocalFraming_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 2),
    _AlPptpStatsLocalFraming_Type()
)
alPptpStatsLocalFraming.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsLocalFraming.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsLocalFraming.setDescription("A set of bits indicating the PPTP framing capabilities of this system.")


class _AlPptpStatsLocalBearer_Type(Integer32):
    """Custom type alPptpStatsLocalBearer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3),
    )


_AlPptpStatsLocalBearer_Type.__name__ = "Integer32"
_AlPptpStatsLocalBearer_Object = MibScalar
alPptpStatsLocalBearer = _AlPptpStatsLocalBearer_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 3),
    _AlPptpStatsLocalBearer_Type()
)
alPptpStatsLocalBearer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsLocalBearer.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsLocalBearer.setDescription("A set of bits indicating the PPTP bearer capabilities of this system.")


class _AlPptpStatsLocalFirmwareRev_Type(OctetString):
    """Custom type alPptpStatsLocalFirmwareRev based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_AlPptpStatsLocalFirmwareRev_Type.__name__ = "OctetString"
_AlPptpStatsLocalFirmwareRev_Object = MibScalar
alPptpStatsLocalFirmwareRev = _AlPptpStatsLocalFirmwareRev_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 4),
    _AlPptpStatsLocalFirmwareRev_Type()
)
alPptpStatsLocalFirmwareRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsLocalFirmwareRev.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsLocalFirmwareRev.setDescription("This object defines the local firmware revision.")
_AlPptpStatsTotalTunnels_Type = Gauge32
_AlPptpStatsTotalTunnels_Object = MibScalar
alPptpStatsTotalTunnels = _AlPptpStatsTotalTunnels_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 5),
    _AlPptpStatsTotalTunnels_Type()
)
alPptpStatsTotalTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTotalTunnels.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTotalTunnels.setDescription("This object returns the total number of tunnels, including those that did not reach the established state.")
_AlPptpStatsActiveTunnels_Type = Gauge32
_AlPptpStatsActiveTunnels_Object = MibScalar
alPptpStatsActiveTunnels = _AlPptpStatsActiveTunnels_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 6),
    _AlPptpStatsActiveTunnels_Type()
)
alPptpStatsActiveTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsActiveTunnels.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsActiveTunnels.setDescription("This object returns the number of tunnels that are currently active.")
_AlPptpStatsMaxTunnels_Type = Gauge32
_AlPptpStatsMaxTunnels_Object = MibScalar
alPptpStatsMaxTunnels = _AlPptpStatsMaxTunnels_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 7),
    _AlPptpStatsMaxTunnels_Type()
)
alPptpStatsMaxTunnels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsMaxTunnels.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsMaxTunnels.setDescription("The maximum number of simultaneously active PPTP tunnels since the system was booted.")
_AlPptpStatsTotalSessions_Type = Gauge32
_AlPptpStatsTotalSessions_Object = MibScalar
alPptpStatsTotalSessions = _AlPptpStatsTotalSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 8),
    _AlPptpStatsTotalSessions_Type()
)
alPptpStatsTotalSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTotalSessions.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTotalSessions.setDescription("This object returns the total number of sessions, including those that did not reach the established state.")
_AlPptpStatsActiveSessions_Type = Gauge32
_AlPptpStatsActiveSessions_Object = MibScalar
alPptpStatsActiveSessions = _AlPptpStatsActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 9),
    _AlPptpStatsActiveSessions_Type()
)
alPptpStatsActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsActiveSessions.setDescription("This object returns the number of sessions that are currently active.")
_AlPptpStatsMaxSessions_Type = Gauge32
_AlPptpStatsMaxSessions_Object = MibScalar
alPptpStatsMaxSessions = _AlPptpStatsMaxSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 10),
    _AlPptpStatsMaxSessions_Type()
)
alPptpStatsMaxSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsMaxSessions.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsMaxSessions.setDescription("The maximum number of simultaneously active PPTP sessions since the system was booted.")
_AlPptpStatsControlRecvOctets_Type = Counter32
_AlPptpStatsControlRecvOctets_Object = MibScalar
alPptpStatsControlRecvOctets = _AlPptpStatsControlRecvOctets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 11),
    _AlPptpStatsControlRecvOctets_Type()
)
alPptpStatsControlRecvOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsControlRecvOctets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsControlRecvOctets.setDescription("This object returns the number of control channel octets received.")
_AlPptpStatsControlRecvPackets_Type = Counter32
_AlPptpStatsControlRecvPackets_Object = MibScalar
alPptpStatsControlRecvPackets = _AlPptpStatsControlRecvPackets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 12),
    _AlPptpStatsControlRecvPackets_Type()
)
alPptpStatsControlRecvPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsControlRecvPackets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsControlRecvPackets.setDescription("This object returns the number of control packets received.")
_AlPptpStatsControlRecvDiscards_Type = Counter32
_AlPptpStatsControlRecvDiscards_Object = MibScalar
alPptpStatsControlRecvDiscards = _AlPptpStatsControlRecvDiscards_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 13),
    _AlPptpStatsControlRecvDiscards_Type()
)
alPptpStatsControlRecvDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsControlRecvDiscards.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsControlRecvDiscards.setDescription("This object returns the number of control packets received that were discarded.")
_AlPptpStatsControlSendOctets_Type = Counter32
_AlPptpStatsControlSendOctets_Object = MibScalar
alPptpStatsControlSendOctets = _AlPptpStatsControlSendOctets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 14),
    _AlPptpStatsControlSendOctets_Type()
)
alPptpStatsControlSendOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsControlSendOctets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsControlSendOctets.setDescription("This object returns the number of control channel octets that were transmitted to tunnel endpoints.")
_AlPptpStatsControlSendPackets_Type = Counter32
_AlPptpStatsControlSendPackets_Object = MibScalar
alPptpStatsControlSendPackets = _AlPptpStatsControlSendPackets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 15),
    _AlPptpStatsControlSendPackets_Type()
)
alPptpStatsControlSendPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsControlSendPackets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsControlSendPackets.setDescription("This object returns the number of control packets that were transmitted to tunnel endpoints.")
_AlPptpStatsPayloadRecvOctets_Type = Counter32
_AlPptpStatsPayloadRecvOctets_Object = MibScalar
alPptpStatsPayloadRecvOctets = _AlPptpStatsPayloadRecvOctets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 16),
    _AlPptpStatsPayloadRecvOctets_Type()
)
alPptpStatsPayloadRecvOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsPayloadRecvOctets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsPayloadRecvOctets.setDescription("This object returns the number of payload channel octets that were received.")
_AlPptpStatsPayloadRecvPackets_Type = Counter32
_AlPptpStatsPayloadRecvPackets_Object = MibScalar
alPptpStatsPayloadRecvPackets = _AlPptpStatsPayloadRecvPackets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 17),
    _AlPptpStatsPayloadRecvPackets_Type()
)
alPptpStatsPayloadRecvPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsPayloadRecvPackets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsPayloadRecvPackets.setDescription("This object returns the number of payload packets that were received.")
_AlPptpStatsPayloadRecvDiscards_Type = Counter32
_AlPptpStatsPayloadRecvDiscards_Object = MibScalar
alPptpStatsPayloadRecvDiscards = _AlPptpStatsPayloadRecvDiscards_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 18),
    _AlPptpStatsPayloadRecvDiscards_Type()
)
alPptpStatsPayloadRecvDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsPayloadRecvDiscards.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsPayloadRecvDiscards.setDescription("This object returns the number of received payload packets that were discarded.")
_AlPptpStatsPayloadSendOctets_Type = Counter32
_AlPptpStatsPayloadSendOctets_Object = MibScalar
alPptpStatsPayloadSendOctets = _AlPptpStatsPayloadSendOctets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 19),
    _AlPptpStatsPayloadSendOctets_Type()
)
alPptpStatsPayloadSendOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsPayloadSendOctets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsPayloadSendOctets.setDescription("This object returns the number of payload channel octets that were transmitted to tunnel peers.")
_AlPptpStatsPayloadSendPackets_Type = Counter32
_AlPptpStatsPayloadSendPackets_Object = MibScalar
alPptpStatsPayloadSendPackets = _AlPptpStatsPayloadSendPackets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 1, 20),
    _AlPptpStatsPayloadSendPackets_Type()
)
alPptpStatsPayloadSendPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsPayloadSendPackets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsPayloadSendPackets.setDescription("This object returns the number of payload packets that were transmitted to tunnel peers.")
_AlPptpStatsTunnelTable_Object = MibTable
alPptpStatsTunnelTable = _AlPptpStatsTunnelTable_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2)
)
if mibBuilder.loadTexts:
    alPptpStatsTunnelTable.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelTable.setDescription("The PPTP tunnel status and statistics table.")
_AlPptpStatsTunnelEntry_Object = MibTableRow
alPptpStatsTunnelEntry = _AlPptpStatsTunnelEntry_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1)
)
alPptpStatsTunnelEntry.setIndexNames(
    (0, "ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelPeerIpAddr"),
)
if mibBuilder.loadTexts:
    alPptpStatsTunnelEntry.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelEntry.setDescription("An entry in the alPptpStatsTunnelTable.")
_AlPptpStatsTunnelRowStatus_Type = RowStatus
_AlPptpStatsTunnelRowStatus_Object = MibTableColumn
alPptpStatsTunnelRowStatus = _AlPptpStatsTunnelRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 1),
    _AlPptpStatsTunnelRowStatus_Type()
)
alPptpStatsTunnelRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    alPptpStatsTunnelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelRowStatus.setDescription("The status of this row. Used to terminate the tunnel, cannot be used to create a tunnel.")
_AlPptpStatsTunnelPeerIpAddr_Type = IpAddress
_AlPptpStatsTunnelPeerIpAddr_Object = MibTableColumn
alPptpStatsTunnelPeerIpAddr = _AlPptpStatsTunnelPeerIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 2),
    _AlPptpStatsTunnelPeerIpAddr_Type()
)
alPptpStatsTunnelPeerIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerIpAddr.setDescription("The peer's IP address for this tunnel.")
_AlPptpStatsTunnelDatastreamId_Type = Integer32
_AlPptpStatsTunnelDatastreamId_Object = MibTableColumn
alPptpStatsTunnelDatastreamId = _AlPptpStatsTunnelDatastreamId_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 3),
    _AlPptpStatsTunnelDatastreamId_Type()
)
alPptpStatsTunnelDatastreamId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelDatastreamId.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelDatastreamId.setDescription("The IP-GRE datastream ID of this tunnel.")
_AlPptpStatsTunnelLocalIpAddr_Type = IpAddress
_AlPptpStatsTunnelLocalIpAddr_Object = MibTableColumn
alPptpStatsTunnelLocalIpAddr = _AlPptpStatsTunnelLocalIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 4),
    _AlPptpStatsTunnelLocalIpAddr_Type()
)
alPptpStatsTunnelLocalIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelLocalIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelLocalIpAddr.setDescription("The local IP address for this tunnel.")
_AlPptpStatsTunnelPeerHostName_Type = DisplayString
_AlPptpStatsTunnelPeerHostName_Object = MibTableColumn
alPptpStatsTunnelPeerHostName = _AlPptpStatsTunnelPeerHostName_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 5),
    _AlPptpStatsTunnelPeerHostName_Type()
)
alPptpStatsTunnelPeerHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerHostName.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerHostName.setDescription("The peer's host name, as indicated by the peer in a Start-Control-Connection packet.")
_AlPptpStatsTunnelPeerVendorName_Type = DisplayString
_AlPptpStatsTunnelPeerVendorName_Object = MibTableColumn
alPptpStatsTunnelPeerVendorName = _AlPptpStatsTunnelPeerVendorName_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 6),
    _AlPptpStatsTunnelPeerVendorName_Type()
)
alPptpStatsTunnelPeerVendorName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerVendorName.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerVendorName.setDescription("The peer's vendor name, as indicated by the peer in a Start-Control-Connection packet.")


class _AlPptpStatsTunnelPeerFirmwareRev_Type(OctetString):
    """Custom type alPptpStatsTunnelPeerFirmwareRev based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_AlPptpStatsTunnelPeerFirmwareRev_Type.__name__ = "OctetString"
_AlPptpStatsTunnelPeerFirmwareRev_Object = MibTableColumn
alPptpStatsTunnelPeerFirmwareRev = _AlPptpStatsTunnelPeerFirmwareRev_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 7),
    _AlPptpStatsTunnelPeerFirmwareRev_Type()
)
alPptpStatsTunnelPeerFirmwareRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerFirmwareRev.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerFirmwareRev.setDescription("This object contains the tunnel peer's firmware revision number. If the tunnel is idle this object should maintain its value from the last time it was connected.")


class _AlPptpStatsTunnelPeerProtVers_Type(OctetString):
    """Custom type alPptpStatsTunnelPeerProtVers based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_AlPptpStatsTunnelPeerProtVers_Type.__name__ = "OctetString"
_AlPptpStatsTunnelPeerProtVers_Object = MibTableColumn
alPptpStatsTunnelPeerProtVers = _AlPptpStatsTunnelPeerProtVers_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 8),
    _AlPptpStatsTunnelPeerProtVers_Type()
)
alPptpStatsTunnelPeerProtVers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerProtVers.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerProtVers.setDescription("This object describes the protocol version and revision of the tunnel peers implementation. The first octet contains the protocol version. The second octet contains the protocol revision.")


class _AlPptpStatsTunnelPeerFramingCap_Type(Integer32):
    """Custom type alPptpStatsTunnelPeerFramingCap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3),
    )


_AlPptpStatsTunnelPeerFramingCap_Type.__name__ = "Integer32"
_AlPptpStatsTunnelPeerFramingCap_Object = MibTableColumn
alPptpStatsTunnelPeerFramingCap = _AlPptpStatsTunnelPeerFramingCap_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 9),
    _AlPptpStatsTunnelPeerFramingCap_Type()
)
alPptpStatsTunnelPeerFramingCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerFramingCap.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerFramingCap.setDescription("This object describes the Framing Capabilities of the tunnel peer. If the tunnel is idle this object should maintain its value from the last time it was connected.")


class _AlPptpStatsTunnelPeerBearerCap_Type(Integer32):
    """Custom type alPptpStatsTunnelPeerBearerCap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3),
    )


_AlPptpStatsTunnelPeerBearerCap_Type.__name__ = "Integer32"
_AlPptpStatsTunnelPeerBearerCap_Object = MibTableColumn
alPptpStatsTunnelPeerBearerCap = _AlPptpStatsTunnelPeerBearerCap_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 10),
    _AlPptpStatsTunnelPeerBearerCap_Type()
)
alPptpStatsTunnelPeerBearerCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerBearerCap.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerBearerCap.setDescription("This object describes the Bearer Capabilities of the tunnel peer. If the tunnel is idle this object should maintain its value from the last time it was connected.")
_AlPptpStatsTunnelPeerMaxChan_Type = Integer32
_AlPptpStatsTunnelPeerMaxChan_Object = MibTableColumn
alPptpStatsTunnelPeerMaxChan = _AlPptpStatsTunnelPeerMaxChan_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 11),
    _AlPptpStatsTunnelPeerMaxChan_Type()
)
alPptpStatsTunnelPeerMaxChan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerMaxChan.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelPeerMaxChan.setDescription("The peer's maximum channels value, as indicated by the peer in a Start-Control-Connection packet.")
_AlPptpStatsTunnelActiveSessions_Type = Counter32
_AlPptpStatsTunnelActiveSessions_Object = MibTableColumn
alPptpStatsTunnelActiveSessions = _AlPptpStatsTunnelActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 2, 1, 12),
    _AlPptpStatsTunnelActiveSessions_Type()
)
alPptpStatsTunnelActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsTunnelActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsTunnelActiveSessions.setDescription("This object contains the total number of sessions for this tunnel.")
_AlPptpStatsSessionTable_Object = MibTable
alPptpStatsSessionTable = _AlPptpStatsSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3)
)
if mibBuilder.loadTexts:
    alPptpStatsSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionTable.setDescription("List of active sessions within tunnels.")
_AlPptpStatsSessionEntry_Object = MibTableRow
alPptpStatsSessionEntry = _AlPptpStatsSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1)
)
alPptpStatsSessionEntry.setIndexNames(
    (0, "ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionDatastreamId"),
)
if mibBuilder.loadTexts:
    alPptpStatsSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionEntry.setDescription("An entry in the alPptpStatsSessionTable.")
_AlPptpStatsSessionRowStatus_Type = RowStatus
_AlPptpStatsSessionRowStatus_Object = MibTableColumn
alPptpStatsSessionRowStatus = _AlPptpStatsSessionRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 1),
    _AlPptpStatsSessionRowStatus_Type()
)
alPptpStatsSessionRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    alPptpStatsSessionRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionRowStatus.setDescription("The status of this row. Used to terminate the session, cannot be used to create a Session.")
_AlPptpStatsSessionDatastreamId_Type = Integer32
_AlPptpStatsSessionDatastreamId_Object = MibTableColumn
alPptpStatsSessionDatastreamId = _AlPptpStatsSessionDatastreamId_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 2),
    _AlPptpStatsSessionDatastreamId_Type()
)
alPptpStatsSessionDatastreamId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionDatastreamId.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionDatastreamId.setDescription("The GRE-PPP datastream ID of this tunnel, used as the index for this row.")


class _AlPptpStatsSessionLocalCallId_Type(Integer32):
    """Custom type alPptpStatsSessionLocalCallId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_AlPptpStatsSessionLocalCallId_Type.__name__ = "Integer32"
_AlPptpStatsSessionLocalCallId_Object = MibTableColumn
alPptpStatsSessionLocalCallId = _AlPptpStatsSessionLocalCallId_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 3),
    _AlPptpStatsSessionLocalCallId_Type()
)
alPptpStatsSessionLocalCallId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionLocalCallId.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionLocalCallId.setDescription("The local call ID within the tunnel of the session represented by this row.")


class _AlPptpStatsSessionPeerCallId_Type(Integer32):
    """Custom type alPptpStatsSessionPeerCallId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_AlPptpStatsSessionPeerCallId_Type.__name__ = "Integer32"
_AlPptpStatsSessionPeerCallId_Object = MibTableColumn
alPptpStatsSessionPeerCallId = _AlPptpStatsSessionPeerCallId_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 4),
    _AlPptpStatsSessionPeerCallId_Type()
)
alPptpStatsSessionPeerCallId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionPeerCallId.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionPeerCallId.setDescription("The peer call ID within the tunnel of the session represented by this row.")
_AlPptpStatsSessionUserName_Type = DisplayString
_AlPptpStatsSessionUserName_Object = MibTableColumn
alPptpStatsSessionUserName = _AlPptpStatsSessionUserName_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 5),
    _AlPptpStatsSessionUserName_Type()
)
alPptpStatsSessionUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionUserName.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionUserName.setDescription("This object identifies the peer session name on this interface. This is typically the login name of the remote user. If the user name is unknown to the local tunnel peer then this object will contain a null string.")


class _AlPptpStatsSessionSerial_Type(Integer32):
    """Custom type alPptpStatsSessionSerial based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_AlPptpStatsSessionSerial_Type.__name__ = "Integer32"
_AlPptpStatsSessionSerial_Object = MibTableColumn
alPptpStatsSessionSerial = _AlPptpStatsSessionSerial_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 6),
    _AlPptpStatsSessionSerial_Type()
)
alPptpStatsSessionSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionSerial.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionSerial.setDescription("The call serial number within the tunnel of the session represented by this row.")
_AlPptpStatsSessionMinimumSpeed_Type = Integer32
_AlPptpStatsSessionMinimumSpeed_Object = MibTableColumn
alPptpStatsSessionMinimumSpeed = _AlPptpStatsSessionMinimumSpeed_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 7),
    _AlPptpStatsSessionMinimumSpeed_Type()
)
alPptpStatsSessionMinimumSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionMinimumSpeed.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionMinimumSpeed.setDescription("The lowest acceptable line speed (in bits/second) for this session, as indicated in the Call-Request packet.")
_AlPptpStatsSessionMaximumSpeed_Type = Integer32
_AlPptpStatsSessionMaximumSpeed_Object = MibTableColumn
alPptpStatsSessionMaximumSpeed = _AlPptpStatsSessionMaximumSpeed_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 8),
    _AlPptpStatsSessionMaximumSpeed_Type()
)
alPptpStatsSessionMaximumSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionMaximumSpeed.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionMaximumSpeed.setDescription("The highest acceptable line speed (in bits/second) for this session, as indicated in the Call-Request packet.")
_AlPptpStatsSessionConnectSpeed_Type = Integer32
_AlPptpStatsSessionConnectSpeed_Object = MibTableColumn
alPptpStatsSessionConnectSpeed = _AlPptpStatsSessionConnectSpeed_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 9),
    _AlPptpStatsSessionConnectSpeed_Type()
)
alPptpStatsSessionConnectSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionConnectSpeed.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionConnectSpeed.setDescription("The actual line speed (in bits/second) for this session.")


class _AlPptpStatsSessionBearerType_Type(Integer32):
    """Custom type alPptpStatsSessionBearerType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("analog", 1),
          ("digital", 2),
          ("any", 3))
    )


_AlPptpStatsSessionBearerType_Type.__name__ = "Integer32"
_AlPptpStatsSessionBearerType_Object = MibTableColumn
alPptpStatsSessionBearerType = _AlPptpStatsSessionBearerType_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 10),
    _AlPptpStatsSessionBearerType_Type()
)
alPptpStatsSessionBearerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionBearerType.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionBearerType.setDescription("A value indicating the bearer capability required for this session.")


class _AlPptpStatsSessionFramingType_Type(Integer32):
    """Custom type alPptpStatsSessionFramingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("asynchronous", 1),
          ("synchronous", 2),
          ("either", 3))
    )


_AlPptpStatsSessionFramingType_Type.__name__ = "Integer32"
_AlPptpStatsSessionFramingType_Object = MibTableColumn
alPptpStatsSessionFramingType = _AlPptpStatsSessionFramingType_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 11),
    _AlPptpStatsSessionFramingType_Type()
)
alPptpStatsSessionFramingType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionFramingType.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionFramingType.setDescription("A value indicating the framing capability required for this session.")
_AlPptpStatsSessionPhysicalChannel_Type = Integer32
_AlPptpStatsSessionPhysicalChannel_Object = MibTableColumn
alPptpStatsSessionPhysicalChannel = _AlPptpStatsSessionPhysicalChannel_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 12),
    _AlPptpStatsSessionPhysicalChannel_Type()
)
alPptpStatsSessionPhysicalChannel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionPhysicalChannel.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionPhysicalChannel.setDescription("The physical channel number used for this session.")
_AlPptpStatsSessionLocalWindowSize_Type = Integer32
_AlPptpStatsSessionLocalWindowSize_Object = MibTableColumn
alPptpStatsSessionLocalWindowSize = _AlPptpStatsSessionLocalWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 13),
    _AlPptpStatsSessionLocalWindowSize_Type()
)
alPptpStatsSessionLocalWindowSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionLocalWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionLocalWindowSize.setDescription("The number of received data packets this system will buffer for this session, as indicated in the setup packets for this session.")
_AlPptpStatsSessionPeerWindowSize_Type = Integer32
_AlPptpStatsSessionPeerWindowSize_Object = MibTableColumn
alPptpStatsSessionPeerWindowSize = _AlPptpStatsSessionPeerWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 14),
    _AlPptpStatsSessionPeerWindowSize_Type()
)
alPptpStatsSessionPeerWindowSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionPeerWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionPeerWindowSize.setDescription("The number of received data packets the peer will buffer for this session, as indicated in the setup packets for this session.")
_AlPptpStatsSessionLocalPpd_Type = Integer32
_AlPptpStatsSessionLocalPpd_Object = MibTableColumn
alPptpStatsSessionLocalPpd = _AlPptpStatsSessionLocalPpd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 15),
    _AlPptpStatsSessionLocalPpd_Type()
)
alPptpStatsSessionLocalPpd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionLocalPpd.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionLocalPpd.setDescription("A measure of the packet processing delay that might be imposed on data sent to this system, in units of 1/10 seconds.")
_AlPptpStatsSessionPeerPpd_Type = Integer32
_AlPptpStatsSessionPeerPpd_Object = MibTableColumn
alPptpStatsSessionPeerPpd = _AlPptpStatsSessionPeerPpd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 16),
    _AlPptpStatsSessionPeerPpd_Type()
)
alPptpStatsSessionPeerPpd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionPeerPpd.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionPeerPpd.setDescription("A measure of the packet processing delay that might be imposed on data sent to the peer, in units of 1/10 seconds.")
_AlPptpStatsSessionRecvOctets_Type = Counter32
_AlPptpStatsSessionRecvOctets_Object = MibTableColumn
alPptpStatsSessionRecvOctets = _AlPptpStatsSessionRecvOctets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 17),
    _AlPptpStatsSessionRecvOctets_Type()
)
alPptpStatsSessionRecvOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionRecvOctets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionRecvOctets.setDescription("This object returns the total number payload octets received for this session.")
_AlPptpStatsSessionRecvPackets_Type = Counter32
_AlPptpStatsSessionRecvPackets_Object = MibTableColumn
alPptpStatsSessionRecvPackets = _AlPptpStatsSessionRecvPackets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 18),
    _AlPptpStatsSessionRecvPackets_Type()
)
alPptpStatsSessionRecvPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionRecvPackets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionRecvPackets.setDescription("This object returns the total number of payload packets received for this session.")
_AlPptpStatsSessionRecvDiscards_Type = Counter32
_AlPptpStatsSessionRecvDiscards_Object = MibTableColumn
alPptpStatsSessionRecvDiscards = _AlPptpStatsSessionRecvDiscards_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 19),
    _AlPptpStatsSessionRecvDiscards_Type()
)
alPptpStatsSessionRecvDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionRecvDiscards.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionRecvDiscards.setDescription("This object returns the total number of payload packets received that were discarded for this session.")
_AlPptpStatsSessionRecvZLB_Type = Counter32
_AlPptpStatsSessionRecvZLB_Object = MibTableColumn
alPptpStatsSessionRecvZLB = _AlPptpStatsSessionRecvZLB_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 20),
    _AlPptpStatsSessionRecvZLB_Type()
)
alPptpStatsSessionRecvZLB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionRecvZLB.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionRecvZLB.setDescription("This object returns the total number of Zero Length Body acknowlegement payload packets received for this session.")
_AlPptpStatsSessionSendOctets_Type = Counter32
_AlPptpStatsSessionSendOctets_Object = MibTableColumn
alPptpStatsSessionSendOctets = _AlPptpStatsSessionSendOctets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 21),
    _AlPptpStatsSessionSendOctets_Type()
)
alPptpStatsSessionSendOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionSendOctets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionSendOctets.setDescription("This object returns the total number of payload octets transmitted for this session.")
_AlPptpStatsSessionSendPackets_Type = Counter32
_AlPptpStatsSessionSendPackets_Object = MibTableColumn
alPptpStatsSessionSendPackets = _AlPptpStatsSessionSendPackets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 22),
    _AlPptpStatsSessionSendPackets_Type()
)
alPptpStatsSessionSendPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionSendPackets.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionSendPackets.setDescription("This object returns the total number of payload packets transmitted for this session.")
_AlPptpStatsSessionSendZLB_Type = Counter32
_AlPptpStatsSessionSendZLB_Object = MibTableColumn
alPptpStatsSessionSendZLB = _AlPptpStatsSessionSendZLB_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 23),
    _AlPptpStatsSessionSendZLB_Type()
)
alPptpStatsSessionSendZLB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionSendZLB.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionSendZLB.setDescription("This object returns the total number of Zero Length Body acknowledgement packets transmitted for this session.")
_AlPptpStatsSessionAckTimeouts_Type = Counter32
_AlPptpStatsSessionAckTimeouts_Object = MibTableColumn
alPptpStatsSessionAckTimeouts = _AlPptpStatsSessionAckTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 24),
    _AlPptpStatsSessionAckTimeouts_Type()
)
alPptpStatsSessionAckTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionAckTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionAckTimeouts.setDescription("This object returns the total number of acknowledgement timeouts seen on payload packets for this session.")
_AlPptpStatsSessionLocalFlowOff_Type = TruthValue
_AlPptpStatsSessionLocalFlowOff_Object = MibTableColumn
alPptpStatsSessionLocalFlowOff = _AlPptpStatsSessionLocalFlowOff_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 25),
    _AlPptpStatsSessionLocalFlowOff_Type()
)
alPptpStatsSessionLocalFlowOff.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionLocalFlowOff.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionLocalFlowOff.setDescription("Indicates whether the session is in a locally flowed-off state because the number of outstanding unacknowledged packets received from the peer is equal to the local window size.")
_AlPptpStatsSessionPeerFlowOff_Type = TruthValue
_AlPptpStatsSessionPeerFlowOff_Object = MibTableColumn
alPptpStatsSessionPeerFlowOff = _AlPptpStatsSessionPeerFlowOff_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 26),
    _AlPptpStatsSessionPeerFlowOff_Type()
)
alPptpStatsSessionPeerFlowOff.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionPeerFlowOff.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionPeerFlowOff.setDescription("Indicates whether the session peer is in a flowed-off state because the number of outstanding unacknowledged packets sent to the peer is equal to the peer's window size.")
_AlPptpStatsSessionOutOfWindow_Type = Counter32
_AlPptpStatsSessionOutOfWindow_Object = MibTableColumn
alPptpStatsSessionOutOfWindow = _AlPptpStatsSessionOutOfWindow_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 27),
    _AlPptpStatsSessionOutOfWindow_Type()
)
alPptpStatsSessionOutOfWindow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionOutOfWindow.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionOutOfWindow.setDescription("The number of data packets received from the peer which were received outside of the offered receive window.")
_AlPptpStatsSessionOutOfSequence_Type = Counter32
_AlPptpStatsSessionOutOfSequence_Object = MibTableColumn
alPptpStatsSessionOutOfSequence = _AlPptpStatsSessionOutOfSequence_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 28),
    _AlPptpStatsSessionOutOfSequence_Type()
)
alPptpStatsSessionOutOfSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionOutOfSequence.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionOutOfSequence.setDescription("The number of data packets that were not received in the correct order (as per the sequence number).")
_AlPptpStatsSessionTunnelPeerIpAddr_Type = IpAddress
_AlPptpStatsSessionTunnelPeerIpAddr_Object = MibTableColumn
alPptpStatsSessionTunnelPeerIpAddr = _AlPptpStatsSessionTunnelPeerIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 3, 3, 1, 29),
    _AlPptpStatsSessionTunnelPeerIpAddr_Type()
)
alPptpStatsSessionTunnelPeerIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPptpStatsSessionTunnelPeerIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    alPptpStatsSessionTunnelPeerIpAddr.setDescription("The peer's IP address for the tunnel over which this session is established.")

# Managed Objects groups

altigaPptpStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 3, 2)
)
altigaPptpStatsGroup.setObjects(
      *(("ALTIGA-PPTP-STATS-MIB", "alPptpStatsLocalProtVers"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsLocalFraming"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsLocalBearer"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsLocalFirmwareRev"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTotalTunnels"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsActiveTunnels"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsMaxTunnels"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTotalSessions"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsActiveSessions"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsMaxSessions"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsControlRecvOctets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsControlRecvPackets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsControlRecvDiscards"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsControlSendOctets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsControlSendPackets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsPayloadRecvOctets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsPayloadRecvPackets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsPayloadRecvDiscards"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsPayloadSendOctets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsPayloadSendPackets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelRowStatus"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelDatastreamId"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelLocalIpAddr"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelPeerIpAddr"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelPeerHostName"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelPeerVendorName"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelPeerFirmwareRev"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelPeerProtVers"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelPeerFramingCap"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelPeerBearerCap"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelPeerMaxChan"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsTunnelActiveSessions"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionRowStatus"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionDatastreamId"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionLocalCallId"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionPeerCallId"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionUserName"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionSerial"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionMinimumSpeed"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionMaximumSpeed"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionConnectSpeed"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionBearerType"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionFramingType"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionPhysicalChannel"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionLocalWindowSize"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionPeerWindowSize"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionLocalPpd"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionPeerPpd"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionRecvOctets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionRecvPackets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionRecvDiscards"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionRecvZLB"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionSendOctets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionSendPackets"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionSendZLB"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionAckTimeouts"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionLocalFlowOff"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionPeerFlowOff"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionOutOfWindow"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionOutOfSequence"),
        ("ALTIGA-PPTP-STATS-MIB", "alPptpStatsSessionTunnelPeerIpAddr"))
)
if mibBuilder.loadTexts:
    altigaPptpStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaPptpStatsGroup.setDescription("The objects for PPTP statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaPptpStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 10, 2, 1, 1, 1)
)
altigaPptpStatsMibCompliance.setObjects(
    ("ALTIGA-PPTP-STATS-MIB", "altigaPptpStatsGroup")
)
if mibBuilder.loadTexts:
    altigaPptpStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaPptpStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga PPTP Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-PPTP-STATS-MIB",
    **{"altigaPptpStatsMibModule": altigaPptpStatsMibModule,
       "altigaPptpStatsMibConformance": altigaPptpStatsMibConformance,
       "altigaPptpStatsMibCompliances": altigaPptpStatsMibCompliances,
       "altigaPptpStatsMibCompliance": altigaPptpStatsMibCompliance,
       "altigaPptpStatsGroup": altigaPptpStatsGroup,
       "alStatsPptpGlobal": alStatsPptpGlobal,
       "alPptpStatsLocalProtVers": alPptpStatsLocalProtVers,
       "alPptpStatsLocalFraming": alPptpStatsLocalFraming,
       "alPptpStatsLocalBearer": alPptpStatsLocalBearer,
       "alPptpStatsLocalFirmwareRev": alPptpStatsLocalFirmwareRev,
       "alPptpStatsTotalTunnels": alPptpStatsTotalTunnels,
       "alPptpStatsActiveTunnels": alPptpStatsActiveTunnels,
       "alPptpStatsMaxTunnels": alPptpStatsMaxTunnels,
       "alPptpStatsTotalSessions": alPptpStatsTotalSessions,
       "alPptpStatsActiveSessions": alPptpStatsActiveSessions,
       "alPptpStatsMaxSessions": alPptpStatsMaxSessions,
       "alPptpStatsControlRecvOctets": alPptpStatsControlRecvOctets,
       "alPptpStatsControlRecvPackets": alPptpStatsControlRecvPackets,
       "alPptpStatsControlRecvDiscards": alPptpStatsControlRecvDiscards,
       "alPptpStatsControlSendOctets": alPptpStatsControlSendOctets,
       "alPptpStatsControlSendPackets": alPptpStatsControlSendPackets,
       "alPptpStatsPayloadRecvOctets": alPptpStatsPayloadRecvOctets,
       "alPptpStatsPayloadRecvPackets": alPptpStatsPayloadRecvPackets,
       "alPptpStatsPayloadRecvDiscards": alPptpStatsPayloadRecvDiscards,
       "alPptpStatsPayloadSendOctets": alPptpStatsPayloadSendOctets,
       "alPptpStatsPayloadSendPackets": alPptpStatsPayloadSendPackets,
       "alPptpStatsTunnelTable": alPptpStatsTunnelTable,
       "alPptpStatsTunnelEntry": alPptpStatsTunnelEntry,
       "alPptpStatsTunnelRowStatus": alPptpStatsTunnelRowStatus,
       "alPptpStatsTunnelPeerIpAddr": alPptpStatsTunnelPeerIpAddr,
       "alPptpStatsTunnelDatastreamId": alPptpStatsTunnelDatastreamId,
       "alPptpStatsTunnelLocalIpAddr": alPptpStatsTunnelLocalIpAddr,
       "alPptpStatsTunnelPeerHostName": alPptpStatsTunnelPeerHostName,
       "alPptpStatsTunnelPeerVendorName": alPptpStatsTunnelPeerVendorName,
       "alPptpStatsTunnelPeerFirmwareRev": alPptpStatsTunnelPeerFirmwareRev,
       "alPptpStatsTunnelPeerProtVers": alPptpStatsTunnelPeerProtVers,
       "alPptpStatsTunnelPeerFramingCap": alPptpStatsTunnelPeerFramingCap,
       "alPptpStatsTunnelPeerBearerCap": alPptpStatsTunnelPeerBearerCap,
       "alPptpStatsTunnelPeerMaxChan": alPptpStatsTunnelPeerMaxChan,
       "alPptpStatsTunnelActiveSessions": alPptpStatsTunnelActiveSessions,
       "alPptpStatsSessionTable": alPptpStatsSessionTable,
       "alPptpStatsSessionEntry": alPptpStatsSessionEntry,
       "alPptpStatsSessionRowStatus": alPptpStatsSessionRowStatus,
       "alPptpStatsSessionDatastreamId": alPptpStatsSessionDatastreamId,
       "alPptpStatsSessionLocalCallId": alPptpStatsSessionLocalCallId,
       "alPptpStatsSessionPeerCallId": alPptpStatsSessionPeerCallId,
       "alPptpStatsSessionUserName": alPptpStatsSessionUserName,
       "alPptpStatsSessionSerial": alPptpStatsSessionSerial,
       "alPptpStatsSessionMinimumSpeed": alPptpStatsSessionMinimumSpeed,
       "alPptpStatsSessionMaximumSpeed": alPptpStatsSessionMaximumSpeed,
       "alPptpStatsSessionConnectSpeed": alPptpStatsSessionConnectSpeed,
       "alPptpStatsSessionBearerType": alPptpStatsSessionBearerType,
       "alPptpStatsSessionFramingType": alPptpStatsSessionFramingType,
       "alPptpStatsSessionPhysicalChannel": alPptpStatsSessionPhysicalChannel,
       "alPptpStatsSessionLocalWindowSize": alPptpStatsSessionLocalWindowSize,
       "alPptpStatsSessionPeerWindowSize": alPptpStatsSessionPeerWindowSize,
       "alPptpStatsSessionLocalPpd": alPptpStatsSessionLocalPpd,
       "alPptpStatsSessionPeerPpd": alPptpStatsSessionPeerPpd,
       "alPptpStatsSessionRecvOctets": alPptpStatsSessionRecvOctets,
       "alPptpStatsSessionRecvPackets": alPptpStatsSessionRecvPackets,
       "alPptpStatsSessionRecvDiscards": alPptpStatsSessionRecvDiscards,
       "alPptpStatsSessionRecvZLB": alPptpStatsSessionRecvZLB,
       "alPptpStatsSessionSendOctets": alPptpStatsSessionSendOctets,
       "alPptpStatsSessionSendPackets": alPptpStatsSessionSendPackets,
       "alPptpStatsSessionSendZLB": alPptpStatsSessionSendZLB,
       "alPptpStatsSessionAckTimeouts": alPptpStatsSessionAckTimeouts,
       "alPptpStatsSessionLocalFlowOff": alPptpStatsSessionLocalFlowOff,
       "alPptpStatsSessionPeerFlowOff": alPptpStatsSessionPeerFlowOff,
       "alPptpStatsSessionOutOfWindow": alPptpStatsSessionOutOfWindow,
       "alPptpStatsSessionOutOfSequence": alPptpStatsSessionOutOfSequence,
       "alPptpStatsSessionTunnelPeerIpAddr": alPptpStatsSessionTunnelPeerIpAddr}
)
