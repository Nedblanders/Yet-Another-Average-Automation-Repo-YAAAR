# SNMP MIB module (MPLS-TC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MPLS-TC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:35:27 2026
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

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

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
 transmission) = mibBuilder.importSymbols(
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
    "transmission")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

mplsTCMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 9999, 1)
)
if mibBuilder.loadTexts:
    mplsTCMIB.setRevisions(
        ("2001-01-04 12:00",)
    )
if mibBuilder.loadTexts:
    mplsTCMIB.setLastUpdated("200101040000Z")
if mibBuilder.loadTexts:
    mplsTCMIB.setOrganization("Multiprotocol Label Switching (MPLS) Working Group")
if mibBuilder.loadTexts:
    mplsTCMIB.setContactInfo(" Thomas D. Nadeau Cisco Systems, Inc. tnadeau@cisco.com Joan Cucchiara Crescent Networks jcucchiara@crescentnetworks.com Cheenu Srinivasan Parama Networks, Inc. cheenu@paramanet.com Arun Viswanathan Force10 Networks, Inc. arun@force10networks.com Hans Sjostrand ipUnplugged hans@ipunplugged.com Email comments to the MPLS WG Mailing List at mpls@uu.net.")
if mibBuilder.loadTexts:
    mplsTCMIB.setDescription("This MIB module defines Textual Conventions and OBJECT-IDENTITIES for use in documents defining management information bases (MIBs) for managing MPLS networks.")


# Types definitions


# TEXTUAL-CONVENTIONS



class MplsAtmVcIdentifier(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(32, 65535),
    )

    if mibBuilder.loadTexts:
        description = "The VCI value for a VCL. The maximum VCI value cannot exceed the value allowable by atmInterfaceMaxVciBits defined in ATM-MIB. The minimum value is 32, values 0 to 31 are reserved for other uses by the ITU and ATM Forum. 32 is typically the default value for the Control VC."
    if mibBuilder.loadTexts:
        reference = "Definitions of Textual Conventions and OBJECT- IDENTITIES for ATM Management, RFC 2514, Feb. 1999."


class MplsBitRate(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "An estimate of bandwidth in units of 1,000 bits per second. If this object reports a value of 'n' then the rate of the object is somewhere in the range of 'n-500' to 'n+499'. For objects which do not vary in bit rate, or for those where no accurate estimation can be made, this object should contain the nominal bit rate."


class MplsBurstSize(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "The number of octets of MPLS data that the stream may send back-to-back without concern for policing."


class MplsExtendedTunnelId(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A unique identifier for an MPLS Tunnel. This MAY represent an IpV4 address of the ingress or egress LSR for the tunnel. This value is derived from the Extended Tunnel Id in RSVP or the Ingress Router ID for CR-LDP."
    if mibBuilder.loadTexts:
        reference = "1. Awduche, D., et al., RSVP-TE: Extensions to RSVP for LSP Tunnels, RFC 3209, December 2001. 2. Constraint-Based LSP Setup using LDP, Jamoussi, B., et al., draft-ietf-mpls-cr-ldp-06.txt, November 2001."


class MplsInitialCreationSource(TextualConvention, Integer32):
    status = "current"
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
        *(("other", 1),
          ("snmp", 2),
          ("ldp", 3),
          ("rsvp", 4),
          ("crldp", 5),
          ("policyAgent", 6),
          ("unknown", 7))
    )

    if mibBuilder.loadTexts:
        description = "The entity that originally created the object in question. The values of this enumeration are defined as follows: other(1) - This is used when an entity which has not been enumerated in this textual convention but which is known by the agent. snmp(2) - The Simple Network Management Protocol was used to configure this object initially. ldp(3 - The Label Distribution Protocol was used to configure this object initially. rsvp(4) - The Resource Reservation Protocol was used to configure this object initially. crldp(5) - The Constraint-Based Label Distribution Protocol was used to configure this object initially. policyAgent(6) - A policy agent (perhaps in combination with one of the above protocols) was used to configure this object initially. unknown(7) - the agent cannot discern which component created the object."


class MplsLSPID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )

    if mibBuilder.loadTexts:
        description = "An identifier that is assigned to each LSP and is used to uniquely identify it. This is assigned at the head end of the LSP and can be used by all LSRs to identify this LSP. This value is piggybacked by the signaling protocol when this LSP is signaled within the network. This identifier can then be used at each LSR to identify which labels are being swapped to other labels for this LSP. For IPv4 addresses this results in a 6-octet long cookie."


class MplsLabel(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This value represents an MPLS label as defined in [RFC3031], [RFC3032], [RFC3034] and [RFC3035]."
    if mibBuilder.loadTexts:
        reference = "1. Multiprotocol Label Switching Architecture, Rosen et al, RFC 3031, August 1999. 2. MPLS Label Stack Encoding, Rosen et al, RFC 3032, January 2001. 3. Use of Label Switching on Frame Relay Networks, Conta et al, RFC 3034, January 2001. 4. MPLS using LDP and ATM VC switching, Davie et al, RFC 3035, January 2001."


class MplsLdpGenAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )

    if mibBuilder.loadTexts:
        description = "The value of an network layer or data link layer address."


class MplsLdpIdentifier(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6

    if mibBuilder.loadTexts:
        description = "The LDP identifier is a six octet quantity which is used to identify an Label Switch Router (LSR) label space. The first four octets identify the LSR and must be a globally unique value, such as a 32-bit router ID assigned to the LSR, and the last two octets identify a specific label space within the LSR."


class MplsLdpLabelTypes(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("generic", 1),
          ("atm", 2),
          ("frameRelay", 3))
    )

    if mibBuilder.loadTexts:
        description = "The Layer 2 label types which are defined for MPLS LDP/CRLDP are generic(1), atm(2), or frameRelay(3)."


class MplsLsrIdentifier(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4

    if mibBuilder.loadTexts:
        description = "The Label Switch Router (LSR) identifier is the first 4 bytes of the Label Distribution Protocol (LDP) identifier."


class MplsPathIndex(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A unique identifier used to identify a specific path used by a tunnel."


class MplsPathIndexOrZero(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A unique identifier used to identify a specific path used by a tunnel. If this value is set to 0, it indicates that no path is in use."


class MplsPortNumber(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "A TCP or UDP port number. Along with an IP address identifies a stream of IP traffic uniquely."


class MplsTunnelAffinity(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Include-any, include-all, or exclude-all constraint for link selection."


class MplsTunnelIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "Index into mplsTunnelTable."


class MplsTunnelInstanceIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "Instance index into mplsTunnelTable."


# MIB Managed Objects in the order of their OIDs

_MplsMIB_ObjectIdentity = ObjectIdentity
mplsMIB = _MplsMIB_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 9999)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "MPLS-TC-MIB",
    **{"MplsAtmVcIdentifier": MplsAtmVcIdentifier,
       "MplsBitRate": MplsBitRate,
       "MplsBurstSize": MplsBurstSize,
       "MplsExtendedTunnelId": MplsExtendedTunnelId,
       "MplsInitialCreationSource": MplsInitialCreationSource,
       "MplsLSPID": MplsLSPID,
       "MplsLabel": MplsLabel,
       "MplsLdpGenAddr": MplsLdpGenAddr,
       "MplsLdpIdentifier": MplsLdpIdentifier,
       "MplsLdpLabelTypes": MplsLdpLabelTypes,
       "MplsLsrIdentifier": MplsLsrIdentifier,
       "MplsPathIndex": MplsPathIndex,
       "MplsPathIndexOrZero": MplsPathIndexOrZero,
       "MplsPortNumber": MplsPortNumber,
       "MplsTunnelAffinity": MplsTunnelAffinity,
       "MplsTunnelIndex": MplsTunnelIndex,
       "MplsTunnelInstanceIndex": MplsTunnelInstanceIndex,
       "mplsMIB": mplsMIB,
       "mplsTCMIB": mplsTCMIB}
)
