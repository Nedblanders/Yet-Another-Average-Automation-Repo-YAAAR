# SNMP MIB module (CISCO-CIPTCPIP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CIPTCPIP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:10:04 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoCipTcpIpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 32)
)
if mibBuilder.loadTexts:
    ciscoCipTcpIpMIB.setRevisions(
        ("1998-01-06 00:00",
         "1995-08-21 00:00",
         "1995-04-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCipTcpIpMIB.setLastUpdated("9508210000Z")
if mibBuilder.loadTexts:
    ciscoCipTcpIpMIB.setOrganization("cisco IBM engineering Working Group")
if mibBuilder.loadTexts:
    ciscoCipTcpIpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCipTcpIpMIB.setDescription("This is the MIB module for objects used to manage the cisco TCP/IP stack running on the Cisco Mainframe Channel Connection (CMCC) board. The First application to use this stack is the IBM TCP-Offload feature. The main idea with this application is to replace the TCP/IP stack on the IBM host with a protocol requiring lower host CPU utilization, and have the TCP/IP processing done on the router. There are multiple sets of MIB-II statistics stored by the TCP/IP implementation. Each instance of the MIB-II objects corresponds to an instantiation of the TCP/IP stack which is based on the IP address of the stack. The IP routing table is not supported here.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CipTcpIpObjects_ObjectIdentity = ObjectIdentity
cipTcpIpObjects = _CipTcpIpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1)
)
_CipIpObjects_ObjectIdentity = ObjectIdentity
cipIpObjects = _CipIpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1)
)
_CipIpTable_Object = MibTable
cipIpTable = _CipIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cipIpTable.setStatus("current")
if mibBuilder.loadTexts:
    cipIpTable.setDescription("This table contains a list of parameters and statistics pertaining to each IP stack. Rows are dynamically added to this table via CMCC TCP application MIBS (ie. CISCO-TCPOFFLOAD-MIB).")
_CipIpEntry_Object = MibTableRow
cipIpEntry = _CipIpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1)
)
cipIpEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CIPTCPIP-MIB", "cipIpAddress"),
)
if mibBuilder.loadTexts:
    cipIpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipIpEntry.setDescription("A list of IP stack values.")
_CipIpAddress_Type = IpAddress
_CipIpAddress_Object = MibTableColumn
cipIpAddress = _CipIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 1),
    _CipIpAddress_Type()
)
cipIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cipIpAddress.setDescription("The IP address for this IP stack.")


class _CipIpForwarding_Type(Integer32):
    """Custom type cipIpForwarding based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("forwarding", 1),
          ("notForwarding", 2))
    )


_CipIpForwarding_Type.__name__ = "Integer32"
_CipIpForwarding_Object = MibTableColumn
cipIpForwarding = _CipIpForwarding_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 2),
    _CipIpForwarding_Type()
)
cipIpForwarding.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipIpForwarding.setStatus("current")
if mibBuilder.loadTexts:
    cipIpForwarding.setDescription("The indication of whether this entity is acting as an IP gateway in respect to the forwarding of datagrams received by, but not addressed to, this entity. IP gateways forward datagrams. IP hosts do not (except those source-routed via the host). Note that for some managed nodes, this object may take on only a subset of the values possible. Accordingly, it is appropriate for an agent to return a `badValue' response if a management station attempts to change this object to an inappropriate value.")


class _CipIpDefaultTTL_Type(Integer32):
    """Custom type cipIpDefaultTTL based on Integer32"""
    defaultValue = 64

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CipIpDefaultTTL_Type.__name__ = "Integer32"
_CipIpDefaultTTL_Object = MibTableColumn
cipIpDefaultTTL = _CipIpDefaultTTL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 3),
    _CipIpDefaultTTL_Type()
)
cipIpDefaultTTL.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipIpDefaultTTL.setStatus("current")
if mibBuilder.loadTexts:
    cipIpDefaultTTL.setDescription("The default value inserted into the Time-To-Live field of the IP header of datagrams originated at this entity, whenever a TTL value is not supplied by the transport layer protocol.")
_CipIpInReceives_Type = Counter32
_CipIpInReceives_Object = MibTableColumn
cipIpInReceives = _CipIpInReceives_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 4),
    _CipIpInReceives_Type()
)
cipIpInReceives.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpInReceives.setStatus("current")
if mibBuilder.loadTexts:
    cipIpInReceives.setDescription("The total number of input datagrams received from interfaces, including those received in error, for this IP Address instance.")
_CipIpInHdrErrors_Type = Counter32
_CipIpInHdrErrors_Object = MibTableColumn
cipIpInHdrErrors = _CipIpInHdrErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 5),
    _CipIpInHdrErrors_Type()
)
cipIpInHdrErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpInHdrErrors.setStatus("current")
if mibBuilder.loadTexts:
    cipIpInHdrErrors.setDescription("The number of input datagrams discarded due to errors in their IP headers, including bad checksums, version number mismatch, other format errors, time-to-live exceeded, errors discovered in processing their IP options, etc.")
_CipIpInAddrErrors_Type = Counter32
_CipIpInAddrErrors_Object = MibTableColumn
cipIpInAddrErrors = _CipIpInAddrErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 6),
    _CipIpInAddrErrors_Type()
)
cipIpInAddrErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpInAddrErrors.setStatus("current")
if mibBuilder.loadTexts:
    cipIpInAddrErrors.setDescription("The number of input datagrams discarded because the IP address in their IP header's destination field was not a valid address to be received at this entity. This count includes invalid addresses (e.g., 0.0.0.0) and addresses of unsupported Classes (e.g., Class E). For entities which are not IP Gateways and therefore do not forward datagrams, this counter includes datagrams discarded because the destination address was not a local address.")
_CipIpForwDatagrams_Type = Counter32
_CipIpForwDatagrams_Object = MibTableColumn
cipIpForwDatagrams = _CipIpForwDatagrams_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 7),
    _CipIpForwDatagrams_Type()
)
cipIpForwDatagrams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpForwDatagrams.setStatus("current")
if mibBuilder.loadTexts:
    cipIpForwDatagrams.setDescription("The number of input datagrams for which this entity was not their final IP destination, as a result of which an attempt was made to find a route to forward them to that final destination. In entities which do not act as IP Gateways, this counter will include only those packets which were Source-Routed via this entity, and the Source- Route option processing was successful.")
_CipIpInUnknownProtos_Type = Counter32
_CipIpInUnknownProtos_Object = MibTableColumn
cipIpInUnknownProtos = _CipIpInUnknownProtos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 8),
    _CipIpInUnknownProtos_Type()
)
cipIpInUnknownProtos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpInUnknownProtos.setStatus("current")
if mibBuilder.loadTexts:
    cipIpInUnknownProtos.setDescription("The number of locally-addressed datagrams received successfully but discarded because of an unknown or unsupported protocol.")
_CipIpInDiscards_Type = Counter32
_CipIpInDiscards_Object = MibTableColumn
cipIpInDiscards = _CipIpInDiscards_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 9),
    _CipIpInDiscards_Type()
)
cipIpInDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpInDiscards.setStatus("current")
if mibBuilder.loadTexts:
    cipIpInDiscards.setDescription("The number of input IP datagrams for which no problems were encountered to prevent their continued processing, but which were discarded (e.g., for lack of buffer space). Note that this counter does not include any datagrams discarded while awaiting re-assembly.")
_CipIpInDelivers_Type = Counter32
_CipIpInDelivers_Object = MibTableColumn
cipIpInDelivers = _CipIpInDelivers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 10),
    _CipIpInDelivers_Type()
)
cipIpInDelivers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpInDelivers.setStatus("current")
if mibBuilder.loadTexts:
    cipIpInDelivers.setDescription("The total number of input datagrams successfully delivered to IP user-protocols (including ICMP).")
_CipIpOutRequests_Type = Counter32
_CipIpOutRequests_Object = MibTableColumn
cipIpOutRequests = _CipIpOutRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 11),
    _CipIpOutRequests_Type()
)
cipIpOutRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpOutRequests.setStatus("current")
if mibBuilder.loadTexts:
    cipIpOutRequests.setDescription("The total number of IP datagrams which local IP user-protocols (including ICMP) supplied to IP in requests for transmission. Note that this counter does not include any datagrams counted in ipForwDatagrams.")
_CipIpOutDiscards_Type = Counter32
_CipIpOutDiscards_Object = MibTableColumn
cipIpOutDiscards = _CipIpOutDiscards_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 12),
    _CipIpOutDiscards_Type()
)
cipIpOutDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpOutDiscards.setStatus("current")
if mibBuilder.loadTexts:
    cipIpOutDiscards.setDescription("The number of output IP datagrams for which no problem was encountered to prevent their transmission to their destination, but which were discarded (e.g., for lack of buffer space). Note that this counter would include datagrams counted in ipForwDatagrams if any such packets met this (discretionary) discard criterion.")
_CipIpOutNoRoutes_Type = Counter32
_CipIpOutNoRoutes_Object = MibTableColumn
cipIpOutNoRoutes = _CipIpOutNoRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 13),
    _CipIpOutNoRoutes_Type()
)
cipIpOutNoRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpOutNoRoutes.setStatus("current")
if mibBuilder.loadTexts:
    cipIpOutNoRoutes.setDescription("The number of IP datagrams discarded because no route could be found to transmit them to their destination. Note that this counter includes any packets counted in ipForwDatagrams which meet this `no-route' criterion. Note that this includes any datagrams which a host cannot route because all of its default gateways are down.")
_CipIpReasmTimeout_Type = Integer32
_CipIpReasmTimeout_Object = MibTableColumn
cipIpReasmTimeout = _CipIpReasmTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 14),
    _CipIpReasmTimeout_Type()
)
cipIpReasmTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpReasmTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cipIpReasmTimeout.setDescription("The maximum number of seconds which received fragments are held while they are awaiting reassembly at this entity.")
_CipIpReasmReqds_Type = Counter32
_CipIpReasmReqds_Object = MibTableColumn
cipIpReasmReqds = _CipIpReasmReqds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 15),
    _CipIpReasmReqds_Type()
)
cipIpReasmReqds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpReasmReqds.setStatus("current")
if mibBuilder.loadTexts:
    cipIpReasmReqds.setDescription("The number of IP fragments received which needed to be reassembled at this entity.")
_CipIpReasmOKs_Type = Counter32
_CipIpReasmOKs_Object = MibTableColumn
cipIpReasmOKs = _CipIpReasmOKs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 16),
    _CipIpReasmOKs_Type()
)
cipIpReasmOKs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpReasmOKs.setStatus("current")
if mibBuilder.loadTexts:
    cipIpReasmOKs.setDescription("The number of IP datagrams successfully re- assembled.")
_CipIpReasmFails_Type = Counter32
_CipIpReasmFails_Object = MibTableColumn
cipIpReasmFails = _CipIpReasmFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 17),
    _CipIpReasmFails_Type()
)
cipIpReasmFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpReasmFails.setStatus("current")
if mibBuilder.loadTexts:
    cipIpReasmFails.setDescription("The number of failures detected by the IP re- assembly algorithm (for whatever reason: timed out, errors, etc). Note that this is not necessarily a count of discarded IP fragments since some algorithms (notably the algorithm in RFC 815) can lose track of the number of fragments by combining them as they are received.")
_CipIpFragOKs_Type = Counter32
_CipIpFragOKs_Object = MibTableColumn
cipIpFragOKs = _CipIpFragOKs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 18),
    _CipIpFragOKs_Type()
)
cipIpFragOKs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpFragOKs.setStatus("current")
if mibBuilder.loadTexts:
    cipIpFragOKs.setDescription("The number of IP datagrams that have been successfully fragmented at this entity.")
_CipIpFragFails_Type = Counter32
_CipIpFragFails_Object = MibTableColumn
cipIpFragFails = _CipIpFragFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 19),
    _CipIpFragFails_Type()
)
cipIpFragFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpFragFails.setStatus("current")
if mibBuilder.loadTexts:
    cipIpFragFails.setDescription("The number of IP datagrams that have been discarded because they needed to be fragmented at this entity but could not be, e.g., because their Don't Fragment flag was set.")
_CipIpFragCreates_Type = Counter32
_CipIpFragCreates_Object = MibTableColumn
cipIpFragCreates = _CipIpFragCreates_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 20),
    _CipIpFragCreates_Type()
)
cipIpFragCreates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpFragCreates.setStatus("current")
if mibBuilder.loadTexts:
    cipIpFragCreates.setDescription("The number of IP datagram fragments that have been generated as a result of fragmentation at this entity.")
_CipIpRoutingDiscards_Type = Counter32
_CipIpRoutingDiscards_Object = MibTableColumn
cipIpRoutingDiscards = _CipIpRoutingDiscards_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 1, 1, 1, 21),
    _CipIpRoutingDiscards_Type()
)
cipIpRoutingDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIpRoutingDiscards.setStatus("current")
if mibBuilder.loadTexts:
    cipIpRoutingDiscards.setDescription("The number of routing entries which were chosen to be discarded even though they are valid. One possible reason for discarding such an entry could be to free-up buffer space for other routing entries.")
_CipTcpObjects_ObjectIdentity = ObjectIdentity
cipTcpObjects = _CipTcpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2)
)
_CipTcpStackTable_Object = MibTable
cipTcpStackTable = _CipTcpStackTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cipTcpStackTable.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpStackTable.setDescription("This table contains a list of parameters pertaining to each TCP stack. Rows are dynamically added to this table via CMCC TCP application MIBS (ie. CISCO-TCPOFFLOAD-MIB).")
_CipTcpStackEntry_Object = MibTableRow
cipTcpStackEntry = _CipTcpStackEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1)
)
cipTcpStackEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CIPTCPIP-MIB", "cipIpAddress"),
)
if mibBuilder.loadTexts:
    cipTcpStackEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpStackEntry.setDescription("A list of TCP stack values.")


class _CipTcpRtoAlgorithm_Type(Integer32):
    """Custom type cipTcpRtoAlgorithm based on Integer32"""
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
        *(("other", 1),
          ("constant", 2),
          ("rsre", 3),
          ("vanj", 4))
    )


_CipTcpRtoAlgorithm_Type.__name__ = "Integer32"
_CipTcpRtoAlgorithm_Object = MibTableColumn
cipTcpRtoAlgorithm = _CipTcpRtoAlgorithm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 1),
    _CipTcpRtoAlgorithm_Type()
)
cipTcpRtoAlgorithm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpRtoAlgorithm.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpRtoAlgorithm.setDescription("The algorithm used to determine the timeout value used for retransmitting unacknowledged octets.")
_CipTcpRtoMin_Type = Integer32
_CipTcpRtoMin_Object = MibTableColumn
cipTcpRtoMin = _CipTcpRtoMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 2),
    _CipTcpRtoMin_Type()
)
cipTcpRtoMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpRtoMin.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpRtoMin.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipTcpRtoMin.setDescription("The minimum value permitted by a TCP implementation for the retransmission timeout, measured in milliseconds. More refined semantics for objects of this type depend upon the algorithm used to determine the retransmission timeout. In particular, when the timeout algorithm is rsre(3), an object of this type has the semantics of the LBOUND quantity described in RFC 793.")
_CipTcpRtoMax_Type = Integer32
_CipTcpRtoMax_Object = MibTableColumn
cipTcpRtoMax = _CipTcpRtoMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 3),
    _CipTcpRtoMax_Type()
)
cipTcpRtoMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpRtoMax.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpRtoMax.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cipTcpRtoMax.setDescription("The maximum value permitted by a TCP implementation for the retransmission timeout, measured in milliseconds. More refined semantics for objects of this type depend upon the algorithm used to determine the retransmission timeout. In particular, when the timeout algorithm is rsre(3), an object of this type has the semantics of the UBOUND quantity described in RFC 793.")
_CipTcpMaxConn_Type = Integer32
_CipTcpMaxConn_Object = MibTableColumn
cipTcpMaxConn = _CipTcpMaxConn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 4),
    _CipTcpMaxConn_Type()
)
cipTcpMaxConn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpMaxConn.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpMaxConn.setDescription("The limit on the total number of TCP connections the entity can support. In entities where the maximum number of connections is dynamic, this object should contain the value -1.")
_CipTcpActiveOpens_Type = Counter32
_CipTcpActiveOpens_Object = MibTableColumn
cipTcpActiveOpens = _CipTcpActiveOpens_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 5),
    _CipTcpActiveOpens_Type()
)
cipTcpActiveOpens.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpActiveOpens.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpActiveOpens.setDescription("The number of times TCP connections have made a direct transition to the SYN-SENT state from the CLOSED state.")
_CipTcpPassiveOpens_Type = Counter32
_CipTcpPassiveOpens_Object = MibTableColumn
cipTcpPassiveOpens = _CipTcpPassiveOpens_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 6),
    _CipTcpPassiveOpens_Type()
)
cipTcpPassiveOpens.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpPassiveOpens.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpPassiveOpens.setDescription("The number of times TCP connections have made a direct transition to the SYN-RCVD state from the LISTEN state.")
_CipTcpAttemptFails_Type = Counter32
_CipTcpAttemptFails_Object = MibTableColumn
cipTcpAttemptFails = _CipTcpAttemptFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 7),
    _CipTcpAttemptFails_Type()
)
cipTcpAttemptFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpAttemptFails.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpAttemptFails.setDescription("The number of times TCP connections have made a direct transition to the CLOSED state from either the SYN-SENT state or the SYN-RCVD state, plus the number of times TCP connections have made a direct transition to the LISTEN state from the SYN-RCVD state.")
_CipTcpEstabResets_Type = Counter32
_CipTcpEstabResets_Object = MibTableColumn
cipTcpEstabResets = _CipTcpEstabResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 8),
    _CipTcpEstabResets_Type()
)
cipTcpEstabResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpEstabResets.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpEstabResets.setDescription("The number of times TCP connections have made a direct transition to the CLOSED state from either the ESTABLISHED state or the CLOSE-WAIT state.")
_CipTcpCurrEstab_Type = Gauge32
_CipTcpCurrEstab_Object = MibTableColumn
cipTcpCurrEstab = _CipTcpCurrEstab_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 9),
    _CipTcpCurrEstab_Type()
)
cipTcpCurrEstab.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpCurrEstab.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpCurrEstab.setDescription("The number of TCP connections for which the current state is either ESTABLISHED or CLOSE- WAIT.")
_CipTcpInSegs_Type = Counter32
_CipTcpInSegs_Object = MibTableColumn
cipTcpInSegs = _CipTcpInSegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 10),
    _CipTcpInSegs_Type()
)
cipTcpInSegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpInSegs.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpInSegs.setDescription("The total number of segments received, including those received in error. This count includes segments received on currently established connections.")
_CipTcpOutSegs_Type = Counter32
_CipTcpOutSegs_Object = MibTableColumn
cipTcpOutSegs = _CipTcpOutSegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 11),
    _CipTcpOutSegs_Type()
)
cipTcpOutSegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpOutSegs.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpOutSegs.setDescription("The total number of segments sent, including those on current connections but excluding those containing only retransmitted octets.")
_CipTcpRetransSegs_Type = Counter32
_CipTcpRetransSegs_Object = MibTableColumn
cipTcpRetransSegs = _CipTcpRetransSegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 12),
    _CipTcpRetransSegs_Type()
)
cipTcpRetransSegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpRetransSegs.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpRetransSegs.setDescription("The total number of segments retransmitted - that is, the number of TCP segments transmitted containing one or more previously transmitted octets.")
_CipTcpInErrs_Type = Counter32
_CipTcpInErrs_Object = MibTableColumn
cipTcpInErrs = _CipTcpInErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 13),
    _CipTcpInErrs_Type()
)
cipTcpInErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpInErrs.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpInErrs.setDescription("The total number of segments received in error (e.g., bad TCP checksums).")
_CipTcpOutRsts_Type = Counter32
_CipTcpOutRsts_Object = MibTableColumn
cipTcpOutRsts = _CipTcpOutRsts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 1, 1, 14),
    _CipTcpOutRsts_Type()
)
cipTcpOutRsts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpOutRsts.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpOutRsts.setDescription("The number of TCP segments sent containing the RST flag.")
_CipTcpConnTable_Object = MibTable
cipTcpConnTable = _CipTcpConnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cipTcpConnTable.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpConnTable.setDescription("This table contains a list of parameters pertaining to the connections for a particular TCP Offload stack.")
_CipTcpConnEntry_Object = MibTableRow
cipTcpConnEntry = _CipTcpConnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 2, 1)
)
cipTcpConnEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CIPTCPIP-MIB", "cipIpAddress"),
    (0, "CISCO-CIPTCPIP-MIB", "cipTcpConnLocalPort"),
    (0, "CISCO-CIPTCPIP-MIB", "cipTcpConnRemAddress"),
    (0, "CISCO-CIPTCPIP-MIB", "cipTcpConnRemPort"),
)
if mibBuilder.loadTexts:
    cipTcpConnEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpConnEntry.setDescription("A list of TCP connection values.")


class _CipTcpConnLocalPort_Type(Integer32):
    """Custom type cipTcpConnLocalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CipTcpConnLocalPort_Type.__name__ = "Integer32"
_CipTcpConnLocalPort_Object = MibTableColumn
cipTcpConnLocalPort = _CipTcpConnLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 2, 1, 1),
    _CipTcpConnLocalPort_Type()
)
cipTcpConnLocalPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipTcpConnLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpConnLocalPort.setDescription("The local port number for this TCP connection.")
_CipTcpConnRemAddress_Type = IpAddress
_CipTcpConnRemAddress_Object = MibTableColumn
cipTcpConnRemAddress = _CipTcpConnRemAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 2, 1, 2),
    _CipTcpConnRemAddress_Type()
)
cipTcpConnRemAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipTcpConnRemAddress.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpConnRemAddress.setDescription("The remote IP address for this TCP connection.")


class _CipTcpConnRemPort_Type(Integer32):
    """Custom type cipTcpConnRemPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CipTcpConnRemPort_Type.__name__ = "Integer32"
_CipTcpConnRemPort_Object = MibTableColumn
cipTcpConnRemPort = _CipTcpConnRemPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 2, 1, 3),
    _CipTcpConnRemPort_Type()
)
cipTcpConnRemPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipTcpConnRemPort.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpConnRemPort.setDescription("The remote port number for this TCP connection.")


class _CipTcpConnState_Type(Integer32):
    """Custom type cipTcpConnState based on Integer32"""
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
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("closed", 1),
          ("listen", 2),
          ("synSent", 3),
          ("synReceived", 4),
          ("established", 5),
          ("finWait1", 6),
          ("finWait2", 7),
          ("closeWait", 8),
          ("lastAck", 9),
          ("closing", 10),
          ("timeWait", 11),
          ("deleteTCB", 12))
    )


_CipTcpConnState_Type.__name__ = "Integer32"
_CipTcpConnState_Object = MibTableColumn
cipTcpConnState = _CipTcpConnState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 2, 1, 4),
    _CipTcpConnState_Type()
)
cipTcpConnState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipTcpConnState.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpConnState.setDescription("The state of this TCP connection. The only value which may be set by a management station is deleteTCB(12). Accordingly, it is appropriate for an agent to return a `badValue' response if a management station attempts to set this object to any other value. If a management station sets this object to the value deleteTCB(12), then this has the effect of deleting the TCB (as defined in RFC 793) of the corresponding connection on the managed node, resulting in immediate termination of the connection. As an implementation-specific option, a RST segment may be sent from the managed node to the other TCP endpoint (note however that RST segments are not sent reliably).")
_CipTcpConnInHCBytes_Type = Counter64
_CipTcpConnInHCBytes_Object = MibTableColumn
cipTcpConnInHCBytes = _CipTcpConnInHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 2, 1, 5),
    _CipTcpConnInHCBytes_Type()
)
cipTcpConnInHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpConnInHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpConnInHCBytes.setUnits("octets")
if mibBuilder.loadTexts:
    cipTcpConnInHCBytes.setDescription("The number of bytes sent for this TCP connection. NOTE: This is a 64 bit (High Capacity) version of the cipCardCsnaStatsBytesTxd counter for use with SNMP Version 2 Managers")
_CipTcpConnInBytes_Type = Counter32
_CipTcpConnInBytes_Object = MibTableColumn
cipTcpConnInBytes = _CipTcpConnInBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 2, 1, 6),
    _CipTcpConnInBytes_Type()
)
cipTcpConnInBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpConnInBytes.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpConnInBytes.setUnits("octets")
if mibBuilder.loadTexts:
    cipTcpConnInBytes.setDescription("The number of bytes sent for this TCP connection. NOTE: To support SNMP Version 1 Managers, this variable is supplied as a 32 bit value which can wrap very frequently.")
_CipTcpConnOutHCBytes_Type = Counter64
_CipTcpConnOutHCBytes_Object = MibTableColumn
cipTcpConnOutHCBytes = _CipTcpConnOutHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 2, 1, 7),
    _CipTcpConnOutHCBytes_Type()
)
cipTcpConnOutHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpConnOutHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpConnOutHCBytes.setUnits("octets")
if mibBuilder.loadTexts:
    cipTcpConnOutHCBytes.setDescription("The number of bytes received for this TCP connection. NOTE: This is a 64 bit (High Capacity) version of the cipCardCsnaStatsBytesTxd counter for use with SNMP Version 2 Managers")
_CipTcpConnOutBytes_Type = Counter32
_CipTcpConnOutBytes_Object = MibTableColumn
cipTcpConnOutBytes = _CipTcpConnOutBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 2, 2, 1, 8),
    _CipTcpConnOutBytes_Type()
)
cipTcpConnOutBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipTcpConnOutBytes.setStatus("current")
if mibBuilder.loadTexts:
    cipTcpConnOutBytes.setUnits("octets")
if mibBuilder.loadTexts:
    cipTcpConnOutBytes.setDescription("The number of bytes received for this TCP connection. NOTE: To support SNMP Version 1 Managers, this variable is supplied as a 32 bit value which can wrap very frequently.")
_CipIcmpObjects_ObjectIdentity = ObjectIdentity
cipIcmpObjects = _CipIcmpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3)
)
_CipIcmpTable_Object = MibTable
cipIcmpTable = _CipIcmpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cipIcmpTable.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpTable.setDescription("This table contains a list of parameters pertaining to each ICMP stack. Rows are dynamically added to this table via CMCC TCP application MIBS (ie. CISCO-TCPOFFLOAD-MIB).")
_CipIcmpEntry_Object = MibTableRow
cipIcmpEntry = _CipIcmpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1)
)
cipIcmpEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CIPTCPIP-MIB", "cipIpAddress"),
)
if mibBuilder.loadTexts:
    cipIcmpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpEntry.setDescription("A list of ICMP values.")
_CipIcmpInMsgs_Type = Counter32
_CipIcmpInMsgs_Object = MibTableColumn
cipIcmpInMsgs = _CipIcmpInMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 1),
    _CipIcmpInMsgs_Type()
)
cipIcmpInMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpInMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpInMsgs.setDescription("The total number of ICMP messages which the entity received. Note that this counter includes all those counted by icmpInErrors.")
_CipIcmpInErrors_Type = Counter32
_CipIcmpInErrors_Object = MibTableColumn
cipIcmpInErrors = _CipIcmpInErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 2),
    _CipIcmpInErrors_Type()
)
cipIcmpInErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpInErrors.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpInErrors.setDescription("The number of ICMP messages which the entity received but determined as having ICMP-specific errors (bad ICMP checksums, bad length, etc.).")
_CipIcmpInDestUnreachs_Type = Counter32
_CipIcmpInDestUnreachs_Object = MibTableColumn
cipIcmpInDestUnreachs = _CipIcmpInDestUnreachs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 3),
    _CipIcmpInDestUnreachs_Type()
)
cipIcmpInDestUnreachs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpInDestUnreachs.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpInDestUnreachs.setDescription("The number of ICMP Destination Unreachable messages received.")
_CipIcmpInTimeExcds_Type = Counter32
_CipIcmpInTimeExcds_Object = MibTableColumn
cipIcmpInTimeExcds = _CipIcmpInTimeExcds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 4),
    _CipIcmpInTimeExcds_Type()
)
cipIcmpInTimeExcds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpInTimeExcds.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpInTimeExcds.setDescription("The number of ICMP Time Exceeded messages received.")
_CipIcmpInParmProbs_Type = Counter32
_CipIcmpInParmProbs_Object = MibTableColumn
cipIcmpInParmProbs = _CipIcmpInParmProbs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 5),
    _CipIcmpInParmProbs_Type()
)
cipIcmpInParmProbs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpInParmProbs.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpInParmProbs.setDescription("The number of ICMP Parameter Problem messages received.")
_CipIcmpInSrcQuenchs_Type = Counter32
_CipIcmpInSrcQuenchs_Object = MibTableColumn
cipIcmpInSrcQuenchs = _CipIcmpInSrcQuenchs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 6),
    _CipIcmpInSrcQuenchs_Type()
)
cipIcmpInSrcQuenchs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpInSrcQuenchs.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpInSrcQuenchs.setDescription("The number of ICMP Source Quench messages received.")
_CipIcmpInRedirects_Type = Counter32
_CipIcmpInRedirects_Object = MibTableColumn
cipIcmpInRedirects = _CipIcmpInRedirects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 7),
    _CipIcmpInRedirects_Type()
)
cipIcmpInRedirects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpInRedirects.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpInRedirects.setDescription("The number of ICMP Redirect messages received.")
_CipIcmpInEchos_Type = Counter32
_CipIcmpInEchos_Object = MibTableColumn
cipIcmpInEchos = _CipIcmpInEchos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 8),
    _CipIcmpInEchos_Type()
)
cipIcmpInEchos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpInEchos.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpInEchos.setDescription("The number of ICMP Echo (request) messages received.")
_CipIcmpInAddrMaskReps_Type = Counter32
_CipIcmpInAddrMaskReps_Object = MibTableColumn
cipIcmpInAddrMaskReps = _CipIcmpInAddrMaskReps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 9),
    _CipIcmpInAddrMaskReps_Type()
)
cipIcmpInAddrMaskReps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpInAddrMaskReps.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpInAddrMaskReps.setDescription("The number of ICMP Address Mask Reply messages received.")
_CipIcmpOutMsgs_Type = Counter32
_CipIcmpOutMsgs_Object = MibTableColumn
cipIcmpOutMsgs = _CipIcmpOutMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 10),
    _CipIcmpOutMsgs_Type()
)
cipIcmpOutMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpOutMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpOutMsgs.setDescription("The total number of ICMP messages which this entity attempted to send. Note that this counter includes all those counted by icmpOutErrors.")
_CipIcmpOutErrors_Type = Counter32
_CipIcmpOutErrors_Object = MibTableColumn
cipIcmpOutErrors = _CipIcmpOutErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 11),
    _CipIcmpOutErrors_Type()
)
cipIcmpOutErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpOutErrors.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpOutErrors.setDescription("The number of ICMP messages which this entity did not send due to problems discovered within ICMP such as a lack of buffers. This value should not include errors discovered outside the ICMP layer such as the inability of IP to route the resultant datagram. In some implementations there may be no types of error which contribute to this counter's value.")
_CipIcmpOutDestUnreachs_Type = Counter32
_CipIcmpOutDestUnreachs_Object = MibTableColumn
cipIcmpOutDestUnreachs = _CipIcmpOutDestUnreachs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 12),
    _CipIcmpOutDestUnreachs_Type()
)
cipIcmpOutDestUnreachs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpOutDestUnreachs.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpOutDestUnreachs.setDescription("The number of ICMP Destination Unreachable messages sent.")
_CipIcmpOutEchos_Type = Counter32
_CipIcmpOutEchos_Object = MibTableColumn
cipIcmpOutEchos = _CipIcmpOutEchos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 13),
    _CipIcmpOutEchos_Type()
)
cipIcmpOutEchos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpOutEchos.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpOutEchos.setDescription("The number of ICMP Echo (request) messages sent.")
_CipIcmpOutEchoReps_Type = Counter32
_CipIcmpOutEchoReps_Object = MibTableColumn
cipIcmpOutEchoReps = _CipIcmpOutEchoReps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 14),
    _CipIcmpOutEchoReps_Type()
)
cipIcmpOutEchoReps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpOutEchoReps.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpOutEchoReps.setDescription("The number of ICMP Echo Reply messages sent.")
_CipIcmpOutTimestamps_Type = Counter32
_CipIcmpOutTimestamps_Object = MibTableColumn
cipIcmpOutTimestamps = _CipIcmpOutTimestamps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 15),
    _CipIcmpOutTimestamps_Type()
)
cipIcmpOutTimestamps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpOutTimestamps.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpOutTimestamps.setDescription("The number of ICMP Timestamp (request) messages sent.")
_CipIcmpOutTimestampReps_Type = Counter32
_CipIcmpOutTimestampReps_Object = MibTableColumn
cipIcmpOutTimestampReps = _CipIcmpOutTimestampReps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 16),
    _CipIcmpOutTimestampReps_Type()
)
cipIcmpOutTimestampReps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpOutTimestampReps.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpOutTimestampReps.setDescription("The number of ICMP Timestamp Reply messages sent.")
_CipIcmpOutAddrMasks_Type = Counter32
_CipIcmpOutAddrMasks_Object = MibTableColumn
cipIcmpOutAddrMasks = _CipIcmpOutAddrMasks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 17),
    _CipIcmpOutAddrMasks_Type()
)
cipIcmpOutAddrMasks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpOutAddrMasks.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpOutAddrMasks.setDescription("The number of ICMP Address Mask Request messages sent.")
_CipIcmpOutAddrMaskReps_Type = Counter32
_CipIcmpOutAddrMaskReps_Object = MibTableColumn
cipIcmpOutAddrMaskReps = _CipIcmpOutAddrMaskReps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 3, 1, 1, 18),
    _CipIcmpOutAddrMaskReps_Type()
)
cipIcmpOutAddrMaskReps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipIcmpOutAddrMaskReps.setStatus("current")
if mibBuilder.loadTexts:
    cipIcmpOutAddrMaskReps.setDescription("The number of ICMP Address Mask Reply messages sent.")
_CipUdpObjects_ObjectIdentity = ObjectIdentity
cipUdpObjects = _CipUdpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 4)
)
_CipUdpTable_Object = MibTable
cipUdpTable = _CipUdpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cipUdpTable.setStatus("current")
if mibBuilder.loadTexts:
    cipUdpTable.setDescription("This table contains a list of parameters pertaining to each UDP stack. Rows are dynamically added to this table via CMCC TCP application MIBS (ie. CISCO-TCPOFFLOAD-MIB).")
_CipUdpEntry_Object = MibTableRow
cipUdpEntry = _CipUdpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 4, 1, 1)
)
cipUdpEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CIPTCPIP-MIB", "cipIpAddress"),
)
if mibBuilder.loadTexts:
    cipUdpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipUdpEntry.setDescription("A list of UDP stack values.")
_CipUdpInDatagrams_Type = Counter32
_CipUdpInDatagrams_Object = MibTableColumn
cipUdpInDatagrams = _CipUdpInDatagrams_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 4, 1, 1, 1),
    _CipUdpInDatagrams_Type()
)
cipUdpInDatagrams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUdpInDatagrams.setStatus("current")
if mibBuilder.loadTexts:
    cipUdpInDatagrams.setDescription("The total number of UDP datagrams delivered to UDP users.")
_CipUdpNoPorts_Type = Counter32
_CipUdpNoPorts_Object = MibTableColumn
cipUdpNoPorts = _CipUdpNoPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 4, 1, 1, 2),
    _CipUdpNoPorts_Type()
)
cipUdpNoPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUdpNoPorts.setStatus("current")
if mibBuilder.loadTexts:
    cipUdpNoPorts.setDescription("The total number of received UDP datagrams for which there was no application at the destination port.")
_CipUdpInErrors_Type = Counter32
_CipUdpInErrors_Object = MibTableColumn
cipUdpInErrors = _CipUdpInErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 4, 1, 1, 3),
    _CipUdpInErrors_Type()
)
cipUdpInErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUdpInErrors.setStatus("current")
if mibBuilder.loadTexts:
    cipUdpInErrors.setDescription("The number of received UDP datagrams that could not be delivered for reasons other than the lack of an application at the destination port.")
_CipUdpOutDatagrams_Type = Counter32
_CipUdpOutDatagrams_Object = MibTableColumn
cipUdpOutDatagrams = _CipUdpOutDatagrams_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 4, 1, 1, 4),
    _CipUdpOutDatagrams_Type()
)
cipUdpOutDatagrams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUdpOutDatagrams.setStatus("current")
if mibBuilder.loadTexts:
    cipUdpOutDatagrams.setDescription("The total number of UDP datagrams sent from this entity.")
_CipUdpListenersTable_Object = MibTable
cipUdpListenersTable = _CipUdpListenersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cipUdpListenersTable.setStatus("current")
if mibBuilder.loadTexts:
    cipUdpListenersTable.setDescription("This table contains a list of parameters pertaining to the listeners for a particular UDP stack.")
_CipUdpListenersEntry_Object = MibTableRow
cipUdpListenersEntry = _CipUdpListenersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 4, 2, 1)
)
cipUdpListenersEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CIPTCPIP-MIB", "cipIpAddress"),
    (0, "CISCO-CIPTCPIP-MIB", "cipUdpLocalPort"),
)
if mibBuilder.loadTexts:
    cipUdpListenersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipUdpListenersEntry.setDescription("A list of UDP listener values.")


class _CipUdpLocalPort_Type(Integer32):
    """Custom type cipUdpLocalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CipUdpLocalPort_Type.__name__ = "Integer32"
_CipUdpLocalPort_Object = MibTableColumn
cipUdpLocalPort = _CipUdpLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 1, 4, 2, 1, 1),
    _CipUdpLocalPort_Type()
)
cipUdpLocalPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUdpLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    cipUdpLocalPort.setDescription("The local port number for this UDP listener.")
_CiscoCipTcpIpMibConformance_ObjectIdentity = ObjectIdentity
ciscoCipTcpIpMibConformance = _CiscoCipTcpIpMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 2)
)
_CiscoCipTcpIpMibCompliances_ObjectIdentity = ObjectIdentity
ciscoCipTcpIpMibCompliances = _CiscoCipTcpIpMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 2, 1)
)
_CiscoCipTcpIpMibGroups_ObjectIdentity = ObjectIdentity
ciscoCipTcpIpMibGroups = _CiscoCipTcpIpMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 2, 2)
)

# Managed Objects groups

ciscoCipTcpIpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 2, 2, 1)
)
ciscoCipTcpIpGroup.setObjects(
      *(("CISCO-CIPTCPIP-MIB", "cipIpForwarding"),
        ("CISCO-CIPTCPIP-MIB", "cipIpDefaultTTL"),
        ("CISCO-CIPTCPIP-MIB", "cipIpInReceives"),
        ("CISCO-CIPTCPIP-MIB", "cipIpInHdrErrors"),
        ("CISCO-CIPTCPIP-MIB", "cipIpInAddrErrors"),
        ("CISCO-CIPTCPIP-MIB", "cipIpForwDatagrams"),
        ("CISCO-CIPTCPIP-MIB", "cipIpInUnknownProtos"),
        ("CISCO-CIPTCPIP-MIB", "cipIpInDiscards"),
        ("CISCO-CIPTCPIP-MIB", "cipIpInDelivers"),
        ("CISCO-CIPTCPIP-MIB", "cipIpOutRequests"),
        ("CISCO-CIPTCPIP-MIB", "cipIpOutDiscards"),
        ("CISCO-CIPTCPIP-MIB", "cipIpOutNoRoutes"),
        ("CISCO-CIPTCPIP-MIB", "cipIpReasmTimeout"),
        ("CISCO-CIPTCPIP-MIB", "cipIpReasmReqds"),
        ("CISCO-CIPTCPIP-MIB", "cipIpReasmOKs"),
        ("CISCO-CIPTCPIP-MIB", "cipIpReasmFails"),
        ("CISCO-CIPTCPIP-MIB", "cipIpFragOKs"),
        ("CISCO-CIPTCPIP-MIB", "cipIpFragFails"),
        ("CISCO-CIPTCPIP-MIB", "cipIpFragCreates"),
        ("CISCO-CIPTCPIP-MIB", "cipIpRoutingDiscards"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpRtoAlgorithm"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpRtoMin"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpRtoMax"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpMaxConn"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpActiveOpens"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpPassiveOpens"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpAttemptFails"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpEstabResets"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpCurrEstab"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpInSegs"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpOutSegs"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpRetransSegs"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpInErrs"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpOutRsts"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpConnState"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpConnInBytes"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpConnInHCBytes"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpConnOutBytes"),
        ("CISCO-CIPTCPIP-MIB", "cipTcpConnOutHCBytes"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpInMsgs"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpInErrors"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpInDestUnreachs"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpInTimeExcds"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpInParmProbs"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpInSrcQuenchs"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpInRedirects"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpInEchos"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpInAddrMaskReps"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpOutMsgs"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpOutErrors"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpOutDestUnreachs"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpOutEchos"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpOutEchoReps"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpOutTimestamps"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpOutTimestampReps"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpOutAddrMasks"),
        ("CISCO-CIPTCPIP-MIB", "cipIcmpOutAddrMaskReps"),
        ("CISCO-CIPTCPIP-MIB", "cipUdpInDatagrams"),
        ("CISCO-CIPTCPIP-MIB", "cipUdpNoPorts"),
        ("CISCO-CIPTCPIP-MIB", "cipUdpInErrors"),
        ("CISCO-CIPTCPIP-MIB", "cipUdpOutDatagrams"),
        ("CISCO-CIPTCPIP-MIB", "cipUdpLocalPort"))
)
if mibBuilder.loadTexts:
    ciscoCipTcpIpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCipTcpIpGroup.setDescription("A collection of objects providing information for the CMCC TCP/IP protocol stacks.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCipTcpIpMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 32, 2, 1, 1)
)
ciscoCipTcpIpMibCompliance.setObjects(
    ("CISCO-CIPTCPIP-MIB", "ciscoCipTcpIpGroup")
)
if mibBuilder.loadTexts:
    ciscoCipTcpIpMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCipTcpIpMibCompliance.setDescription("The compliance statement for the CMCC TCP/IP Stack.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CIPTCPIP-MIB",
    **{"ciscoCipTcpIpMIB": ciscoCipTcpIpMIB,
       "cipTcpIpObjects": cipTcpIpObjects,
       "cipIpObjects": cipIpObjects,
       "cipIpTable": cipIpTable,
       "cipIpEntry": cipIpEntry,
       "cipIpAddress": cipIpAddress,
       "cipIpForwarding": cipIpForwarding,
       "cipIpDefaultTTL": cipIpDefaultTTL,
       "cipIpInReceives": cipIpInReceives,
       "cipIpInHdrErrors": cipIpInHdrErrors,
       "cipIpInAddrErrors": cipIpInAddrErrors,
       "cipIpForwDatagrams": cipIpForwDatagrams,
       "cipIpInUnknownProtos": cipIpInUnknownProtos,
       "cipIpInDiscards": cipIpInDiscards,
       "cipIpInDelivers": cipIpInDelivers,
       "cipIpOutRequests": cipIpOutRequests,
       "cipIpOutDiscards": cipIpOutDiscards,
       "cipIpOutNoRoutes": cipIpOutNoRoutes,
       "cipIpReasmTimeout": cipIpReasmTimeout,
       "cipIpReasmReqds": cipIpReasmReqds,
       "cipIpReasmOKs": cipIpReasmOKs,
       "cipIpReasmFails": cipIpReasmFails,
       "cipIpFragOKs": cipIpFragOKs,
       "cipIpFragFails": cipIpFragFails,
       "cipIpFragCreates": cipIpFragCreates,
       "cipIpRoutingDiscards": cipIpRoutingDiscards,
       "cipTcpObjects": cipTcpObjects,
       "cipTcpStackTable": cipTcpStackTable,
       "cipTcpStackEntry": cipTcpStackEntry,
       "cipTcpRtoAlgorithm": cipTcpRtoAlgorithm,
       "cipTcpRtoMin": cipTcpRtoMin,
       "cipTcpRtoMax": cipTcpRtoMax,
       "cipTcpMaxConn": cipTcpMaxConn,
       "cipTcpActiveOpens": cipTcpActiveOpens,
       "cipTcpPassiveOpens": cipTcpPassiveOpens,
       "cipTcpAttemptFails": cipTcpAttemptFails,
       "cipTcpEstabResets": cipTcpEstabResets,
       "cipTcpCurrEstab": cipTcpCurrEstab,
       "cipTcpInSegs": cipTcpInSegs,
       "cipTcpOutSegs": cipTcpOutSegs,
       "cipTcpRetransSegs": cipTcpRetransSegs,
       "cipTcpInErrs": cipTcpInErrs,
       "cipTcpOutRsts": cipTcpOutRsts,
       "cipTcpConnTable": cipTcpConnTable,
       "cipTcpConnEntry": cipTcpConnEntry,
       "cipTcpConnLocalPort": cipTcpConnLocalPort,
       "cipTcpConnRemAddress": cipTcpConnRemAddress,
       "cipTcpConnRemPort": cipTcpConnRemPort,
       "cipTcpConnState": cipTcpConnState,
       "cipTcpConnInHCBytes": cipTcpConnInHCBytes,
       "cipTcpConnInBytes": cipTcpConnInBytes,
       "cipTcpConnOutHCBytes": cipTcpConnOutHCBytes,
       "cipTcpConnOutBytes": cipTcpConnOutBytes,
       "cipIcmpObjects": cipIcmpObjects,
       "cipIcmpTable": cipIcmpTable,
       "cipIcmpEntry": cipIcmpEntry,
       "cipIcmpInMsgs": cipIcmpInMsgs,
       "cipIcmpInErrors": cipIcmpInErrors,
       "cipIcmpInDestUnreachs": cipIcmpInDestUnreachs,
       "cipIcmpInTimeExcds": cipIcmpInTimeExcds,
       "cipIcmpInParmProbs": cipIcmpInParmProbs,
       "cipIcmpInSrcQuenchs": cipIcmpInSrcQuenchs,
       "cipIcmpInRedirects": cipIcmpInRedirects,
       "cipIcmpInEchos": cipIcmpInEchos,
       "cipIcmpInAddrMaskReps": cipIcmpInAddrMaskReps,
       "cipIcmpOutMsgs": cipIcmpOutMsgs,
       "cipIcmpOutErrors": cipIcmpOutErrors,
       "cipIcmpOutDestUnreachs": cipIcmpOutDestUnreachs,
       "cipIcmpOutEchos": cipIcmpOutEchos,
       "cipIcmpOutEchoReps": cipIcmpOutEchoReps,
       "cipIcmpOutTimestamps": cipIcmpOutTimestamps,
       "cipIcmpOutTimestampReps": cipIcmpOutTimestampReps,
       "cipIcmpOutAddrMasks": cipIcmpOutAddrMasks,
       "cipIcmpOutAddrMaskReps": cipIcmpOutAddrMaskReps,
       "cipUdpObjects": cipUdpObjects,
       "cipUdpTable": cipUdpTable,
       "cipUdpEntry": cipUdpEntry,
       "cipUdpInDatagrams": cipUdpInDatagrams,
       "cipUdpNoPorts": cipUdpNoPorts,
       "cipUdpInErrors": cipUdpInErrors,
       "cipUdpOutDatagrams": cipUdpOutDatagrams,
       "cipUdpListenersTable": cipUdpListenersTable,
       "cipUdpListenersEntry": cipUdpListenersEntry,
       "cipUdpLocalPort": cipUdpLocalPort,
       "ciscoCipTcpIpMibConformance": ciscoCipTcpIpMibConformance,
       "ciscoCipTcpIpMibCompliances": ciscoCipTcpIpMibCompliances,
       "ciscoCipTcpIpMibCompliance": ciscoCipTcpIpMibCompliance,
       "ciscoCipTcpIpMibGroups": ciscoCipTcpIpMibGroups,
       "ciscoCipTcpIpGroup": ciscoCipTcpIpGroup}
)
