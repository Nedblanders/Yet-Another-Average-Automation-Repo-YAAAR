# SNMP MIB module (INT-SERV-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\INT-SERV-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:32:04 2026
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

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TestAndIncr,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TestAndIncr",
    "TruthValue")


# MODULE-IDENTITY

intSrv = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 52)
)
if mibBuilder.loadTexts:
    intSrv.setLastUpdated("9710030642Z")
if mibBuilder.loadTexts:
    intSrv.setOrganization("IETF Integrated Services Working Group")
if mibBuilder.loadTexts:
    intSrv.setContactInfo(" Fred Baker Postal: Cisco Systems 519 Lado Drive Santa Barbara, California 93111 Tel: +1 805 681 0115 E-Mail: fred@cisco.com John Krawczyk Postal: ArrowPoint Communications 235 Littleton Road Westford, Massachusetts 01886 Tel: +1 508 692 5875 E-Mail: jjk@tiac.net")
if mibBuilder.loadTexts:
    intSrv.setDescription("The MIB module to describe the Integrated Services Protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



class SessionNumber(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The Session Number convention is used for numbers identifying sessions or saved PATH or RESV information. It is a number in the range returned by a TestAndIncr variable, having no protocol meaning whatsoever but serving instead as simple identifier. The alternative was a very complex instance or instance object that became unwieldy."


class Protocol(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "The value of the IP Protocol field of an IP Datagram Header. This identifies the protocol layer above IP. For example, the value 6 is used for TCP and the value 17 is used for UDP. The values of this field are defined in the As- signed Numbers RFC."


class SessionType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "The value of the C-Type field of a Session ob- ject, as defined in the RSVP specification. This value determines the lengths of octet strings and use of certain objects such as the 'port' variables. If the C-Type calls for an IP6 address, one would expect all source, des- tination, and next/previous hop addresses to be 16 bytes long, and for the ports to be UDP/TCP port numbers, for example."


class Port(TextualConvention, OctetString):
    status = "current"
    displayHint = "d"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 4),
    )

    if mibBuilder.loadTexts:
        description = "The value of the UDP or TCP Source or Destina- tion Port field, a virtual destination port or generalized port identifier used with the IPSEC Authentication Header or Encapsulating Security Payload, or other session discriminator. If it is not used, the value should be of length 0. This pair, when coupled with the IP Addresses of the source and destination system and the IP protocol field, uniquely identifies a data stream."


class MessageSize(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The size of a message in bytes. This is used to specify the minimum and maximum size of a message along an integrated services route."


class BitRate(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The rate, in bits/second, that data may move in the context. Applicable contexts minimally include the speed of an interface or virtual circuit, the data rate of a (potentially aggre- gated) data flow, or the data rate to be allo- cated for use by a flow."


class BurstSize(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The number of octets of IP Data, including IP Headers, that a stream may send without concern for policing."


class QosService(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              5)
        )
    )
    namedValues = NamedValues(
        *(("bestEffort", 1),
          ("guaranteedDelay", 2),
          ("controlledLoad", 5))
    )

    if mibBuilder.loadTexts:
        description = "The class of service in use by a flow."


# MIB Managed Objects in the order of their OIDs

_IntSrvObjects_ObjectIdentity = ObjectIdentity
intSrvObjects = _IntSrvObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 1)
)
_IntSrvIfAttribTable_Object = MibTable
intSrvIfAttribTable = _IntSrvIfAttribTable_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 1)
)
if mibBuilder.loadTexts:
    intSrvIfAttribTable.setStatus("current")
if mibBuilder.loadTexts:
    intSrvIfAttribTable.setDescription("The reservable attributes of the system's in- terfaces.")
_IntSrvIfAttribEntry_Object = MibTableRow
intSrvIfAttribEntry = _IntSrvIfAttribEntry_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 1, 1)
)
intSrvIfAttribEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    intSrvIfAttribEntry.setStatus("current")
if mibBuilder.loadTexts:
    intSrvIfAttribEntry.setDescription("The reservable attributes of a given inter- face.")
_IntSrvIfAttribAllocatedBits_Type = BitRate
_IntSrvIfAttribAllocatedBits_Object = MibTableColumn
intSrvIfAttribAllocatedBits = _IntSrvIfAttribAllocatedBits_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 1, 1, 1),
    _IntSrvIfAttribAllocatedBits_Type()
)
intSrvIfAttribAllocatedBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    intSrvIfAttribAllocatedBits.setStatus("current")
if mibBuilder.loadTexts:
    intSrvIfAttribAllocatedBits.setUnits("Bits per second")
if mibBuilder.loadTexts:
    intSrvIfAttribAllocatedBits.setDescription("The number of bits/second currently allocated to reserved sessions on the interface.")
_IntSrvIfAttribMaxAllocatedBits_Type = BitRate
_IntSrvIfAttribMaxAllocatedBits_Object = MibTableColumn
intSrvIfAttribMaxAllocatedBits = _IntSrvIfAttribMaxAllocatedBits_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 1, 1, 2),
    _IntSrvIfAttribMaxAllocatedBits_Type()
)
intSrvIfAttribMaxAllocatedBits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvIfAttribMaxAllocatedBits.setStatus("current")
if mibBuilder.loadTexts:
    intSrvIfAttribMaxAllocatedBits.setUnits("Bits per second")
if mibBuilder.loadTexts:
    intSrvIfAttribMaxAllocatedBits.setDescription("The maximum number of bits/second that may be allocated to reserved sessions on the inter- face.")
_IntSrvIfAttribAllocatedBuffer_Type = BurstSize
_IntSrvIfAttribAllocatedBuffer_Object = MibTableColumn
intSrvIfAttribAllocatedBuffer = _IntSrvIfAttribAllocatedBuffer_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 1, 1, 3),
    _IntSrvIfAttribAllocatedBuffer_Type()
)
intSrvIfAttribAllocatedBuffer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    intSrvIfAttribAllocatedBuffer.setStatus("current")
if mibBuilder.loadTexts:
    intSrvIfAttribAllocatedBuffer.setUnits("Bytes")
if mibBuilder.loadTexts:
    intSrvIfAttribAllocatedBuffer.setDescription("The amount of buffer space required to hold the simultaneous burst of all reserved flows on the interface.")
_IntSrvIfAttribFlows_Type = Gauge32
_IntSrvIfAttribFlows_Object = MibTableColumn
intSrvIfAttribFlows = _IntSrvIfAttribFlows_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 1, 1, 4),
    _IntSrvIfAttribFlows_Type()
)
intSrvIfAttribFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    intSrvIfAttribFlows.setStatus("current")
if mibBuilder.loadTexts:
    intSrvIfAttribFlows.setDescription("The number of reserved flows currently active on this interface. A flow can be created ei- ther from a reservation protocol (such as RSVP or ST-II) or via configuration information.")


class _IntSrvIfAttribPropagationDelay_Type(Integer32):
    """Custom type intSrvIfAttribPropagationDelay based on Integer32"""
    defaultValue = 0


_IntSrvIfAttribPropagationDelay_Type.__name__ = "Integer32"
_IntSrvIfAttribPropagationDelay_Object = MibTableColumn
intSrvIfAttribPropagationDelay = _IntSrvIfAttribPropagationDelay_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 1, 1, 5),
    _IntSrvIfAttribPropagationDelay_Type()
)
intSrvIfAttribPropagationDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvIfAttribPropagationDelay.setStatus("current")
if mibBuilder.loadTexts:
    intSrvIfAttribPropagationDelay.setUnits("microseconds")
if mibBuilder.loadTexts:
    intSrvIfAttribPropagationDelay.setDescription("The amount of propagation delay that this in- terface introduces in addition to that intro- diced by bit propagation delays.")
_IntSrvIfAttribStatus_Type = RowStatus
_IntSrvIfAttribStatus_Object = MibTableColumn
intSrvIfAttribStatus = _IntSrvIfAttribStatus_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 1, 1, 6),
    _IntSrvIfAttribStatus_Type()
)
intSrvIfAttribStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvIfAttribStatus.setStatus("current")
if mibBuilder.loadTexts:
    intSrvIfAttribStatus.setDescription("'active' on interfaces that are configured for RSVP.")
_IntSrvFlowTable_Object = MibTable
intSrvFlowTable = _IntSrvFlowTable_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2)
)
if mibBuilder.loadTexts:
    intSrvFlowTable.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowTable.setDescription("Information describing the reserved flows us- ing the system's interfaces.")
_IntSrvFlowEntry_Object = MibTableRow
intSrvFlowEntry = _IntSrvFlowEntry_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1)
)
intSrvFlowEntry.setIndexNames(
    (0, "INT-SERV-MIB", "intSrvFlowNumber"),
)
if mibBuilder.loadTexts:
    intSrvFlowEntry.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowEntry.setDescription("Information describing the use of a given in- terface by a given flow. The counter intSrvFlowPoliced starts counting at the in- stallation of the flow.")
_IntSrvFlowNumber_Type = SessionNumber
_IntSrvFlowNumber_Object = MibTableColumn
intSrvFlowNumber = _IntSrvFlowNumber_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 1),
    _IntSrvFlowNumber_Type()
)
intSrvFlowNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    intSrvFlowNumber.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowNumber.setDescription("The number of this flow. This is for SNMP In- dexing purposes only and has no relation to any protocol value.")
_IntSrvFlowType_Type = SessionType
_IntSrvFlowType_Object = MibTableColumn
intSrvFlowType = _IntSrvFlowType_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 2),
    _IntSrvFlowType_Type()
)
intSrvFlowType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowType.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowType.setDescription("The type of session (IP4, IP6, IP6 with flow information, etc).")


class _IntSrvFlowOwner_Type(Integer32):
    """Custom type intSrvFlowOwner based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("rsvp", 2),
          ("management", 3))
    )


_IntSrvFlowOwner_Type.__name__ = "Integer32"
_IntSrvFlowOwner_Object = MibTableColumn
intSrvFlowOwner = _IntSrvFlowOwner_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 3),
    _IntSrvFlowOwner_Type()
)
intSrvFlowOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowOwner.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowOwner.setDescription("The process that installed this flow in the queue policy database.")


class _IntSrvFlowDestAddr_Type(OctetString):
    """Custom type intSrvFlowDestAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_IntSrvFlowDestAddr_Type.__name__ = "OctetString"
_IntSrvFlowDestAddr_Object = MibTableColumn
intSrvFlowDestAddr = _IntSrvFlowDestAddr_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 4),
    _IntSrvFlowDestAddr_Type()
)
intSrvFlowDestAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowDestAddr.setDescription("The destination address used by all senders in this session. This object may not be changed when the value of the RowStatus object is 'ac- tive'.")


class _IntSrvFlowSenderAddr_Type(OctetString):
    """Custom type intSrvFlowSenderAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_IntSrvFlowSenderAddr_Type.__name__ = "OctetString"
_IntSrvFlowSenderAddr_Object = MibTableColumn
intSrvFlowSenderAddr = _IntSrvFlowSenderAddr_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 5),
    _IntSrvFlowSenderAddr_Type()
)
intSrvFlowSenderAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowSenderAddr.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowSenderAddr.setDescription("The source address of the sender selected by this reservation. The value of all zeroes in- dicates 'all senders'. This object may not be changed when the value of the RowStatus object is 'active'.")


class _IntSrvFlowDestAddrLength_Type(Integer32):
    """Custom type intSrvFlowDestAddrLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_IntSrvFlowDestAddrLength_Type.__name__ = "Integer32"
_IntSrvFlowDestAddrLength_Object = MibTableColumn
intSrvFlowDestAddrLength = _IntSrvFlowDestAddrLength_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 6),
    _IntSrvFlowDestAddrLength_Type()
)
intSrvFlowDestAddrLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowDestAddrLength.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowDestAddrLength.setDescription("The length of the destination address in bits. This is the CIDR Prefix Length, which for IP4 hosts and multicast addresses is 32 bits. This object may not be changed when the value of the RowStatus object is 'active'.")


class _IntSrvFlowSenderAddrLength_Type(Integer32):
    """Custom type intSrvFlowSenderAddrLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_IntSrvFlowSenderAddrLength_Type.__name__ = "Integer32"
_IntSrvFlowSenderAddrLength_Object = MibTableColumn
intSrvFlowSenderAddrLength = _IntSrvFlowSenderAddrLength_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 7),
    _IntSrvFlowSenderAddrLength_Type()
)
intSrvFlowSenderAddrLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowSenderAddrLength.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowSenderAddrLength.setDescription("The length of the sender's address in bits. This is the CIDR Prefix Length, which for IP4 hosts and multicast addresses is 32 bits. This object may not be changed when the value of the RowStatus object is 'active'.")
_IntSrvFlowProtocol_Type = Protocol
_IntSrvFlowProtocol_Object = MibTableColumn
intSrvFlowProtocol = _IntSrvFlowProtocol_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 8),
    _IntSrvFlowProtocol_Type()
)
intSrvFlowProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowProtocol.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowProtocol.setDescription("The IP Protocol used by a session. This ob- ject may not be changed when the value of the RowStatus object is 'active'.")
_IntSrvFlowDestPort_Type = Port
_IntSrvFlowDestPort_Object = MibTableColumn
intSrvFlowDestPort = _IntSrvFlowDestPort_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 9),
    _IntSrvFlowDestPort_Type()
)
intSrvFlowDestPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowDestPort.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowDestPort.setDescription("The UDP or TCP port number used as a destina- tion port for all senders in this session. If the IP protocol in use, specified by intSrvResvFwdProtocol, is 50 (ESP) or 51 (AH), this represents a virtual destination port number. A value of zero indicates that the IP protocol in use does not have ports. This ob- ject may not be changed when the value of the RowStatus object is 'active'.")
_IntSrvFlowPort_Type = Port
_IntSrvFlowPort_Object = MibTableColumn
intSrvFlowPort = _IntSrvFlowPort_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 10),
    _IntSrvFlowPort_Type()
)
intSrvFlowPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowPort.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowPort.setDescription("The UDP or TCP port number used as a source port for this sender in this session. If the IP protocol in use, specified by intSrvResvFwdProtocol is 50 (ESP) or 51 (AH), this represents a generalized port identifier (GPI). A value of zero indicates that the IP protocol in use does not have ports. This ob- ject may not be changed when the value of the RowStatus object is 'active'.")


class _IntSrvFlowFlowId_Type(Integer32):
    """Custom type intSrvFlowFlowId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_IntSrvFlowFlowId_Type.__name__ = "Integer32"
_IntSrvFlowFlowId_Object = MibTableColumn
intSrvFlowFlowId = _IntSrvFlowFlowId_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 11),
    _IntSrvFlowFlowId_Type()
)
intSrvFlowFlowId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    intSrvFlowFlowId.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowFlowId.setDescription("The flow ID that this sender is using, if this is an IPv6 session.")
_IntSrvFlowInterface_Type = InterfaceIndex
_IntSrvFlowInterface_Object = MibTableColumn
intSrvFlowInterface = _IntSrvFlowInterface_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 12),
    _IntSrvFlowInterface_Type()
)
intSrvFlowInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowInterface.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowInterface.setDescription("The ifIndex value of the interface on which this reservation exists.")


class _IntSrvFlowIfAddr_Type(OctetString):
    """Custom type intSrvFlowIfAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_IntSrvFlowIfAddr_Type.__name__ = "OctetString"
_IntSrvFlowIfAddr_Object = MibTableColumn
intSrvFlowIfAddr = _IntSrvFlowIfAddr_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 13),
    _IntSrvFlowIfAddr_Type()
)
intSrvFlowIfAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowIfAddr.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowIfAddr.setDescription("The IP Address on the ifEntry on which this reservation exists. This is present primarily to support those interfaces which layer multi- ple IP Addresses on the interface.")
_IntSrvFlowRate_Type = BitRate
_IntSrvFlowRate_Object = MibTableColumn
intSrvFlowRate = _IntSrvFlowRate_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 14),
    _IntSrvFlowRate_Type()
)
intSrvFlowRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowRate.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    intSrvFlowRate.setDescription("The Reserved Rate of the sender's data stream. If this is a Controlled Load service flow, this rate is derived from the Tspec rate parameter (r). If this is a Guaranteed service flow, this rate is derived from the Rspec clearing rate parameter (R).")
_IntSrvFlowBurst_Type = BurstSize
_IntSrvFlowBurst_Object = MibTableColumn
intSrvFlowBurst = _IntSrvFlowBurst_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 15),
    _IntSrvFlowBurst_Type()
)
intSrvFlowBurst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowBurst.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowBurst.setUnits("bytes")
if mibBuilder.loadTexts:
    intSrvFlowBurst.setDescription("The size of the largest burst expected from the sender at a time. If this is less than the sender's advertised burst size, the receiver is asking the network to provide flow pacing beyond what would be provided under normal circumstances. Such pac- ing is at the network's option.")
_IntSrvFlowWeight_Type = Integer32
_IntSrvFlowWeight_Object = MibTableColumn
intSrvFlowWeight = _IntSrvFlowWeight_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 16),
    _IntSrvFlowWeight_Type()
)
intSrvFlowWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowWeight.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowWeight.setDescription("The weight used to prioritize the traffic. Note that the interpretation of this object is implementation-specific, as implementations vary in their use of weighting procedures.")
_IntSrvFlowQueue_Type = Integer32
_IntSrvFlowQueue_Object = MibTableColumn
intSrvFlowQueue = _IntSrvFlowQueue_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 17),
    _IntSrvFlowQueue_Type()
)
intSrvFlowQueue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowQueue.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowQueue.setDescription("The number of the queue used by this traffic. Note that the interpretation of this object is implementation-specific, as implementations vary in their use of queue identifiers.")
_IntSrvFlowMinTU_Type = MessageSize
_IntSrvFlowMinTU_Object = MibTableColumn
intSrvFlowMinTU = _IntSrvFlowMinTU_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 18),
    _IntSrvFlowMinTU_Type()
)
intSrvFlowMinTU.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowMinTU.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowMinTU.setDescription("The minimum message size for this flow. The policing algorithm will treat smaller messages as though they are this size.")
_IntSrvFlowMaxTU_Type = MessageSize
_IntSrvFlowMaxTU_Object = MibTableColumn
intSrvFlowMaxTU = _IntSrvFlowMaxTU_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 19),
    _IntSrvFlowMaxTU_Type()
)
intSrvFlowMaxTU.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowMaxTU.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowMaxTU.setDescription("The maximum datagram size for this flow that will conform to the traffic specification. This value cannot exceed the MTU of the interface.")
_IntSrvFlowBestEffort_Type = Counter32
_IntSrvFlowBestEffort_Object = MibTableColumn
intSrvFlowBestEffort = _IntSrvFlowBestEffort_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 20),
    _IntSrvFlowBestEffort_Type()
)
intSrvFlowBestEffort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    intSrvFlowBestEffort.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowBestEffort.setDescription("The number of packets that were remanded to best effort service.")
_IntSrvFlowPoliced_Type = Counter32
_IntSrvFlowPoliced_Object = MibTableColumn
intSrvFlowPoliced = _IntSrvFlowPoliced_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 21),
    _IntSrvFlowPoliced_Type()
)
intSrvFlowPoliced.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    intSrvFlowPoliced.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowPoliced.setDescription("The number of packets policed since the incep- tion of the flow's service.")


class _IntSrvFlowDiscard_Type(TruthValue):
    """Custom type intSrvFlowDiscard based on TruthValue"""
    defaultValue = 2


_IntSrvFlowDiscard_Type.__name__ = "TruthValue"
_IntSrvFlowDiscard_Object = MibTableColumn
intSrvFlowDiscard = _IntSrvFlowDiscard_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 22),
    _IntSrvFlowDiscard_Type()
)
intSrvFlowDiscard.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowDiscard.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowDiscard.setDescription("If 'true', the flow is to incur loss when traffic is policed. If 'false', policed traff- ic is treated as best effort traffic.")
_IntSrvFlowService_Type = QosService
_IntSrvFlowService_Object = MibTableColumn
intSrvFlowService = _IntSrvFlowService_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 23),
    _IntSrvFlowService_Type()
)
intSrvFlowService.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    intSrvFlowService.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowService.setDescription("The QoS service being applied to this flow.")


class _IntSrvFlowOrder_Type(Integer32):
    """Custom type intSrvFlowOrder based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_IntSrvFlowOrder_Type.__name__ = "Integer32"
_IntSrvFlowOrder_Object = MibTableColumn
intSrvFlowOrder = _IntSrvFlowOrder_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 24),
    _IntSrvFlowOrder_Type()
)
intSrvFlowOrder.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowOrder.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowOrder.setDescription("In the event of ambiguity, the order in which the classifier should make its comparisons. The row with intSrvFlowOrder=0 is tried first, and comparisons proceed in the order of in- creasing value. Non-serial implementations of the classifier should emulate this behavior.")
_IntSrvFlowStatus_Type = RowStatus
_IntSrvFlowStatus_Object = MibTableColumn
intSrvFlowStatus = _IntSrvFlowStatus_Object(
    (1, 3, 6, 1, 2, 1, 52, 1, 2, 1, 25),
    _IntSrvFlowStatus_Type()
)
intSrvFlowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvFlowStatus.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowStatus.setDescription("'active' for all active flows. This object may be used to install static classifier infor- mation, delete classifier information, or au- thorize such.")
_IntSrvGenObjects_ObjectIdentity = ObjectIdentity
intSrvGenObjects = _IntSrvGenObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 2)
)
_IntSrvFlowNewIndex_Type = TestAndIncr
_IntSrvFlowNewIndex_Object = MibScalar
intSrvFlowNewIndex = _IntSrvFlowNewIndex_Object(
    (1, 3, 6, 1, 2, 1, 52, 2, 1),
    _IntSrvFlowNewIndex_Type()
)
intSrvFlowNewIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    intSrvFlowNewIndex.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowNewIndex.setDescription("This object is used to assign values to intSrvFlowNumber as described in 'Textual Con- ventions for SNMPv2'. The network manager reads the object, and then writes the value back in the SET that creates a new instance of intSrvFlowEntry. If the SET fails with the code 'inconsistentValue', then the process must be repeated; If the SET succeeds, then the ob- ject is incremented, and the new instance is created according to the manager's directions.")
_IntSrvNotifications_ObjectIdentity = ObjectIdentity
intSrvNotifications = _IntSrvNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 3)
)
_IntSrvConformance_ObjectIdentity = ObjectIdentity
intSrvConformance = _IntSrvConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 4)
)
_IntSrvGroups_ObjectIdentity = ObjectIdentity
intSrvGroups = _IntSrvGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 4, 1)
)
_IntSrvCompliances_ObjectIdentity = ObjectIdentity
intSrvCompliances = _IntSrvCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 4, 2)
)

# Managed Objects groups

intSrvIfAttribGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 52, 4, 1, 1)
)
intSrvIfAttribGroup.setObjects(
      *(("INT-SERV-MIB", "intSrvIfAttribAllocatedBits"),
        ("INT-SERV-MIB", "intSrvIfAttribMaxAllocatedBits"),
        ("INT-SERV-MIB", "intSrvIfAttribAllocatedBuffer"),
        ("INT-SERV-MIB", "intSrvIfAttribFlows"),
        ("INT-SERV-MIB", "intSrvIfAttribPropagationDelay"),
        ("INT-SERV-MIB", "intSrvIfAttribStatus"))
)
if mibBuilder.loadTexts:
    intSrvIfAttribGroup.setStatus("current")
if mibBuilder.loadTexts:
    intSrvIfAttribGroup.setDescription("These objects are required for Systems sup- porting the Integrated Services Architecture.")

intSrvFlowsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 52, 4, 1, 2)
)
intSrvFlowsGroup.setObjects(
      *(("INT-SERV-MIB", "intSrvFlowType"),
        ("INT-SERV-MIB", "intSrvFlowOwner"),
        ("INT-SERV-MIB", "intSrvFlowDestAddr"),
        ("INT-SERV-MIB", "intSrvFlowSenderAddr"),
        ("INT-SERV-MIB", "intSrvFlowDestAddrLength"),
        ("INT-SERV-MIB", "intSrvFlowSenderAddrLength"),
        ("INT-SERV-MIB", "intSrvFlowProtocol"),
        ("INT-SERV-MIB", "intSrvFlowDestPort"),
        ("INT-SERV-MIB", "intSrvFlowPort"),
        ("INT-SERV-MIB", "intSrvFlowFlowId"),
        ("INT-SERV-MIB", "intSrvFlowInterface"),
        ("INT-SERV-MIB", "intSrvFlowBestEffort"),
        ("INT-SERV-MIB", "intSrvFlowRate"),
        ("INT-SERV-MIB", "intSrvFlowBurst"),
        ("INT-SERV-MIB", "intSrvFlowWeight"),
        ("INT-SERV-MIB", "intSrvFlowQueue"),
        ("INT-SERV-MIB", "intSrvFlowMinTU"),
        ("INT-SERV-MIB", "intSrvFlowMaxTU"),
        ("INT-SERV-MIB", "intSrvFlowDiscard"),
        ("INT-SERV-MIB", "intSrvFlowPoliced"),
        ("INT-SERV-MIB", "intSrvFlowService"),
        ("INT-SERV-MIB", "intSrvFlowIfAddr"),
        ("INT-SERV-MIB", "intSrvFlowOrder"),
        ("INT-SERV-MIB", "intSrvFlowStatus"))
)
if mibBuilder.loadTexts:
    intSrvFlowsGroup.setStatus("current")
if mibBuilder.loadTexts:
    intSrvFlowsGroup.setDescription("These objects are required for Systems sup- porting the Integrated Services Architecture.")

intSrvGenObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 52, 4, 1, 3)
)
intSrvGenObjectsGroup.setObjects(
    ("INT-SERV-MIB", "intSrvFlowNewIndex")
)
if mibBuilder.loadTexts:
    intSrvGenObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    intSrvGenObjectsGroup.setDescription("These objects are required for Systems sup- porting the Integrated Services Architecture.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

intSrvCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 52, 4, 2, 1)
)
intSrvCompliance.setObjects(
      *(("INT-SERV-MIB", "intSrvIfAttribGroup"),
        ("INT-SERV-MIB", "intSrvFlowsGroup"),
        ("INT-SERV-MIB", "intSrvGenObjectsGroup"))
)
if mibBuilder.loadTexts:
    intSrvCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    intSrvCompliance.setDescription("The compliance statement ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "INT-SERV-MIB",
    **{"SessionNumber": SessionNumber,
       "Protocol": Protocol,
       "SessionType": SessionType,
       "Port": Port,
       "MessageSize": MessageSize,
       "BitRate": BitRate,
       "BurstSize": BurstSize,
       "QosService": QosService,
       "intSrv": intSrv,
       "intSrvObjects": intSrvObjects,
       "intSrvIfAttribTable": intSrvIfAttribTable,
       "intSrvIfAttribEntry": intSrvIfAttribEntry,
       "intSrvIfAttribAllocatedBits": intSrvIfAttribAllocatedBits,
       "intSrvIfAttribMaxAllocatedBits": intSrvIfAttribMaxAllocatedBits,
       "intSrvIfAttribAllocatedBuffer": intSrvIfAttribAllocatedBuffer,
       "intSrvIfAttribFlows": intSrvIfAttribFlows,
       "intSrvIfAttribPropagationDelay": intSrvIfAttribPropagationDelay,
       "intSrvIfAttribStatus": intSrvIfAttribStatus,
       "intSrvFlowTable": intSrvFlowTable,
       "intSrvFlowEntry": intSrvFlowEntry,
       "intSrvFlowNumber": intSrvFlowNumber,
       "intSrvFlowType": intSrvFlowType,
       "intSrvFlowOwner": intSrvFlowOwner,
       "intSrvFlowDestAddr": intSrvFlowDestAddr,
       "intSrvFlowSenderAddr": intSrvFlowSenderAddr,
       "intSrvFlowDestAddrLength": intSrvFlowDestAddrLength,
       "intSrvFlowSenderAddrLength": intSrvFlowSenderAddrLength,
       "intSrvFlowProtocol": intSrvFlowProtocol,
       "intSrvFlowDestPort": intSrvFlowDestPort,
       "intSrvFlowPort": intSrvFlowPort,
       "intSrvFlowFlowId": intSrvFlowFlowId,
       "intSrvFlowInterface": intSrvFlowInterface,
       "intSrvFlowIfAddr": intSrvFlowIfAddr,
       "intSrvFlowRate": intSrvFlowRate,
       "intSrvFlowBurst": intSrvFlowBurst,
       "intSrvFlowWeight": intSrvFlowWeight,
       "intSrvFlowQueue": intSrvFlowQueue,
       "intSrvFlowMinTU": intSrvFlowMinTU,
       "intSrvFlowMaxTU": intSrvFlowMaxTU,
       "intSrvFlowBestEffort": intSrvFlowBestEffort,
       "intSrvFlowPoliced": intSrvFlowPoliced,
       "intSrvFlowDiscard": intSrvFlowDiscard,
       "intSrvFlowService": intSrvFlowService,
       "intSrvFlowOrder": intSrvFlowOrder,
       "intSrvFlowStatus": intSrvFlowStatus,
       "intSrvGenObjects": intSrvGenObjects,
       "intSrvFlowNewIndex": intSrvFlowNewIndex,
       "intSrvNotifications": intSrvNotifications,
       "intSrvConformance": intSrvConformance,
       "intSrvGroups": intSrvGroups,
       "intSrvIfAttribGroup": intSrvIfAttribGroup,
       "intSrvFlowsGroup": intSrvFlowsGroup,
       "intSrvGenObjectsGroup": intSrvGenObjectsGroup,
       "intSrvCompliances": intSrvCompliances,
       "intSrvCompliance": intSrvCompliance}
)
