# SNMP MIB module (INT-SERV-GUARANTEED-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\INT-SERV-GUARANTEED-MIB.my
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(intSrv,) = mibBuilder.importSymbols(
    "INT-SERV-MIB",
    "intSrv")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

intSrvGuaranteed = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 52, 4)
)
if mibBuilder.loadTexts:
    intSrvGuaranteed.setLastUpdated("9511030500Z")
if mibBuilder.loadTexts:
    intSrvGuaranteed.setOrganization("IETF Integrated Services Working Group")
if mibBuilder.loadTexts:
    intSrvGuaranteed.setContactInfo(" Fred Baker Postal: Cisco Systems 519 Lado Drive Santa Barbara, California 93111 Tel: +1 805 681 0115 E-Mail: fred@cisco.com")
if mibBuilder.loadTexts:
    intSrvGuaranteed.setDescription("The MIB module to describe the Guaranteed Service of the Integrated Services Protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_IntSrvGuaranteedObjects_ObjectIdentity = ObjectIdentity
intSrvGuaranteedObjects = _IntSrvGuaranteedObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 4, 1)
)
_IntSrvGuaranteedIfTable_Object = MibTable
intSrvGuaranteedIfTable = _IntSrvGuaranteedIfTable_Object(
    (1, 3, 6, 1, 2, 1, 52, 4, 1, 1)
)
if mibBuilder.loadTexts:
    intSrvGuaranteedIfTable.setStatus("current")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfTable.setDescription("The attributes of the system's interfaces ex- ported by the Guaranteed Service.")
_IntSrvGuaranteedIfEntry_Object = MibTableRow
intSrvGuaranteedIfEntry = _IntSrvGuaranteedIfEntry_Object(
    (1, 3, 6, 1, 2, 1, 52, 4, 1, 1, 1)
)
intSrvGuaranteedIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    intSrvGuaranteedIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfEntry.setDescription("The reservable attributes of a given inter- face.")


class _IntSrvGuaranteedIfC_Type(Integer32):
    """Custom type intSrvGuaranteedIfC based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 268435455),
    )


_IntSrvGuaranteedIfC_Type.__name__ = "Integer32"
_IntSrvGuaranteedIfC_Object = MibTableColumn
intSrvGuaranteedIfC = _IntSrvGuaranteedIfC_Object(
    (1, 3, 6, 1, 2, 1, 52, 4, 1, 1, 1, 1),
    _IntSrvGuaranteedIfC_Type()
)
intSrvGuaranteedIfC.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfC.setStatus("current")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfC.setUnits("bytes")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfC.setDescription("The parameter C is the data backlog resulting from the vagaries of how a specific implementa- tion deviates from a strict bit-by-bit service. So, for instance, for packetized weighted fair queueing, C is set to the Maximum Packet Size. The error term C is measured in units of bytes. An individual element can advertise a C value between 1 and 2**28 (a little over 250 mega- bytes) and the total added over all elements can range as high as (2**32)-1. Should the sum of the different elements delay exceed (2**32)-1, the end-to-end error term should be (2**32)-1.")


class _IntSrvGuaranteedIfD_Type(Integer32):
    """Custom type intSrvGuaranteedIfD based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 268435455),
    )


_IntSrvGuaranteedIfD_Type.__name__ = "Integer32"
_IntSrvGuaranteedIfD_Object = MibTableColumn
intSrvGuaranteedIfD = _IntSrvGuaranteedIfD_Object(
    (1, 3, 6, 1, 2, 1, 52, 4, 1, 1, 1, 2),
    _IntSrvGuaranteedIfD_Type()
)
intSrvGuaranteedIfD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfD.setStatus("current")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfD.setUnits("microseconds")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfD.setDescription("The parameter D at each service element should be set to the maximum packet transfer delay (independent of bucket size) through the ser- vice element. For instance, in a simple router, one might compute the worst case amount of time it make take for a datagram to get through the input interface to the processor, and how long it would take to get from the pro- cessor to the outbound interface (assuming the queueing schemes work correctly). For an Eth- ernet, it might represent the worst case delay if the maximum number of collisions is experi- enced. The error term D is measured in units of one microsecond. An individual element can adver- tise a delay value between 1 and 2**28 (some- what over two minutes) and the total delay ad- ded all elements can range as high as (2**32)- 1. Should the sum of the different elements delay exceed (2**32)-1, the end-to-end delay should be (2**32)-1.")


class _IntSrvGuaranteedIfSlack_Type(Integer32):
    """Custom type intSrvGuaranteedIfSlack based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 268435455),
    )


_IntSrvGuaranteedIfSlack_Type.__name__ = "Integer32"
_IntSrvGuaranteedIfSlack_Object = MibTableColumn
intSrvGuaranteedIfSlack = _IntSrvGuaranteedIfSlack_Object(
    (1, 3, 6, 1, 2, 1, 52, 4, 1, 1, 1, 3),
    _IntSrvGuaranteedIfSlack_Type()
)
intSrvGuaranteedIfSlack.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfSlack.setStatus("current")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfSlack.setDescription("If a network element uses a certain amount of slack, Si, to reduce the amount of resources that it has reserved for a particular flow, i, the value Si should be stored at the network element. Subsequently, if reservation re- freshes are received for flow i, the network element must use the same slack Si without any further computation. This guarantees consisten- cy in the reservation process. As an example for the use of the slack term, consider the case where the required end-to-end delay, Dreq, is larger than the maximum delay of the fluid flow system. The latter is ob- tained by setting R=r in the fluid delay formu- la, and is given by b/r + Ctot/r + Dtot. In this case the slack term is S = Dreq - (b/r + Ctot/r + Dtot). The slack term may be used by the network ele- ments to adjust their local reservations, so that they can admit flows that would otherwise have been rejected. A service element at an in- termediate network element that can internally differentiate between delay and rate guarantees can now take advantage of this information to lower the amount of resources allocated to this flow. For example, by taking an amount of slack s <= S, an RCSD scheduler [5] can increase the local delay bound, d, assigned to the flow, to d+s. Given an RSpec, (Rin, Sin), it would do so by setting Rout = Rin and Sout = Sin - s. Similarly, a network element using a WFQ scheduler can decrease its local reservation from Rin to Rout by using some of the slack in the RSpec. This can be accomplished by using the transformation rules given in the previous section, that ensure that the reduced reserva- tion level will not increase the overall end- to-end delay.")
_IntSrvGuaranteedIfStatus_Type = RowStatus
_IntSrvGuaranteedIfStatus_Object = MibTableColumn
intSrvGuaranteedIfStatus = _IntSrvGuaranteedIfStatus_Object(
    (1, 3, 6, 1, 2, 1, 52, 4, 1, 1, 1, 4),
    _IntSrvGuaranteedIfStatus_Type()
)
intSrvGuaranteedIfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfStatus.setStatus("current")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfStatus.setDescription("'valid' on interfaces that are configured for the Guaranteed Service.")
_IntSrvGuaranteedNotifications_ObjectIdentity = ObjectIdentity
intSrvGuaranteedNotifications = _IntSrvGuaranteedNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 4, 2)
)
_IntSrvGuaranteedConformance_ObjectIdentity = ObjectIdentity
intSrvGuaranteedConformance = _IntSrvGuaranteedConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 4, 3)
)
_IntSrvGuaranteedGroups_ObjectIdentity = ObjectIdentity
intSrvGuaranteedGroups = _IntSrvGuaranteedGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 4, 3, 1)
)
_IntSrvGuaranteedCompliances_ObjectIdentity = ObjectIdentity
intSrvGuaranteedCompliances = _IntSrvGuaranteedCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 52, 4, 3, 2)
)

# Managed Objects groups

intSrvGuaranteedIfAttribGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 52, 4, 3, 1, 2)
)
intSrvGuaranteedIfAttribGroup.setObjects(
      *(("INT-SERV-GUARANTEED-MIB", "intSrvGuaranteedIfC"),
        ("INT-SERV-GUARANTEED-MIB", "intSrvGuaranteedIfD"),
        ("INT-SERV-GUARANTEED-MIB", "intSrvGuaranteedIfSlack"),
        ("INT-SERV-GUARANTEED-MIB", "intSrvGuaranteedIfStatus"))
)
if mibBuilder.loadTexts:
    intSrvGuaranteedIfAttribGroup.setStatus("current")
if mibBuilder.loadTexts:
    intSrvGuaranteedIfAttribGroup.setDescription("These objects are required for Systems sup- porting the Guaranteed Service of the Integrat- ed Services Architecture.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

intSrvGuaranteedCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 52, 4, 3, 2, 1)
)
intSrvGuaranteedCompliance.setObjects(
    ("INT-SERV-GUARANTEED-MIB", "intSrvGuaranteedIfAttribGroup")
)
if mibBuilder.loadTexts:
    intSrvGuaranteedCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    intSrvGuaranteedCompliance.setDescription("The compliance statement ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "INT-SERV-GUARANTEED-MIB",
    **{"intSrvGuaranteed": intSrvGuaranteed,
       "intSrvGuaranteedObjects": intSrvGuaranteedObjects,
       "intSrvGuaranteedIfTable": intSrvGuaranteedIfTable,
       "intSrvGuaranteedIfEntry": intSrvGuaranteedIfEntry,
       "intSrvGuaranteedIfC": intSrvGuaranteedIfC,
       "intSrvGuaranteedIfD": intSrvGuaranteedIfD,
       "intSrvGuaranteedIfSlack": intSrvGuaranteedIfSlack,
       "intSrvGuaranteedIfStatus": intSrvGuaranteedIfStatus,
       "intSrvGuaranteedNotifications": intSrvGuaranteedNotifications,
       "intSrvGuaranteedConformance": intSrvGuaranteedConformance,
       "intSrvGuaranteedGroups": intSrvGuaranteedGroups,
       "intSrvGuaranteedIfAttribGroup": intSrvGuaranteedIfAttribGroup,
       "intSrvGuaranteedCompliances": intSrvGuaranteedCompliances,
       "intSrvGuaranteedCompliance": intSrvGuaranteedCompliance}
)
