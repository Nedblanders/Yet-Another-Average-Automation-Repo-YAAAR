# SNMP MIB module (ATM-TC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ATM-TC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:30 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

atmTCMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 37, 3)
)
if mibBuilder.loadTexts:
    atmTCMIB.setLastUpdated("9810190200Z")
if mibBuilder.loadTexts:
    atmTCMIB.setOrganization("IETF AToMMIB Working Group")
if mibBuilder.loadTexts:
    atmTCMIB.setContactInfo(" Michael Noto Postal: 3Com Corporation 5400 Bayfront Plaza, M/S 3109 Santa Clara, CA 95052 USA Tel: +1 408 326 2218 E-mail: mike_noto@3com.com Ethan Mickey Spiegel Postal: Cisco Systems 170 W. Tasman Dr. San Jose, CA 95134 USA Tel: +1 408 526 6408 E-mail: mspiegel@cisco.com Kaj Tesink Postal: Bellcore 331 Newman Springs Road Red Bank, NJ 07701 USA Tel: +1 732 758 5254 Fax: +1 732 758 4177 E-mail: kaj@bellcore.com")
if mibBuilder.loadTexts:
    atmTCMIB.setDescription("This MIB Module provides Textual Conventions and OBJECT-IDENTITY Objects to be used by ATM systems.")


# Types definitions


# TEXTUAL-CONVENTIONS



class AtmAddr(TextualConvention, OctetString):
    status = "current"
    displayHint = "1x"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 40),
    )

    if mibBuilder.loadTexts:
        description = "An ATM address. The semantics are implied by the length. The address types are: - no address (0 octets) - E.164 (8 octets) - NSAP (20 octets) In addition, when subaddresses are used the AtmAddr may represent the concatenation of address and subaddress. The associated address types are: - E.164, E.164 (16 octets) - E.164, NSAP (28 octets) - NSAP, NSAP (40 octets) Address lengths other than defined in this definition imply address types defined elsewhere. Note: The E.164 address is encoded in BCD format."


class AtmConnCastType(TextualConvention, Integer32):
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
        *(("p2p", 1),
          ("p2mpRoot", 2),
          ("p2mpLeaf", 3))
    )

    if mibBuilder.loadTexts:
        description = "The type of topology of a connection (point- to-point, point-to-multipoint). In the case of point-to-multipoint, the orientation of this VPL or VCL in the connection. On a host: - p2mpRoot indicates that the host is the root of the p2mp connection. - p2mpLeaf indicates that the host is a leaf of the p2mp connection. On a switch interface: - p2mpRoot indicates that cells received by the switching fabric from the interface are from the root of the p2mp connection. - p2mpLeaf indicates that cells transmitted to the interface from the switching fabric are to the leaf of the p2mp connection."


class AtmConnKind(TextualConvention, Integer32):
    status = "current"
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
        *(("pvc", 1),
          ("svcIncoming", 2),
          ("svcOutgoing", 3),
          ("spvcInitiator", 4),
          ("spvcTarget", 5))
    )

    if mibBuilder.loadTexts:
        description = "The type of call control used for an ATM connection at a particular interface. The use is as follows: pvc(1) Virtual link of a PVC. Should not be used for an PVC/SVC (i.e., Soft PVC) crossconnect. svcIncoming(2) Virtual link established after a received signaling request to setup an SVC. svcOutgoing(3) Virtual link established after a transmitted or forwarded signaling request to setup an SVC. spvcInitiator(4) Virtual link at the PVC side of an SVC/PVC crossconnect, where the switch is the initiator of the Soft PVC setup. spvcTarget(5) Virtual link at the PVC side of an SVC/PVC crossconnect, where the switch is the target of the Soft PVC setup. For PVCs, a pvc virtual link is always cross- connected to a pvc virtual link. For SVCs, an svcIncoming virtual link is always cross- connected to an svcOutgoing virtual link. For Soft PVCs, an spvcInitiator is either cross-connected to an svcOutgoing or an spvcTarget, and an spvcTarget is either cross-connected to an svcIncoming or an spvcInitiator."


class AtmIlmiNetworkPrefix(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(13, 13),
    )

    if mibBuilder.loadTexts:
        description = "A network prefix used for ILMI address registration. In the case of ATM endsystem addresses (AESAs), the network prefix is the first 13 octets of the address which includes the AFI, IDI, and HO-DSP fields. In the case of native E.164 addresses, the network prefix is the entire E.164 address encoded in 8 octets, as if it were an E.164 IDP in an ATM endsystem address structure."
    if mibBuilder.loadTexts:
        reference = "ATM Forum, Integrated Local Management Interface (ILMI) Specification, Version 4.0, af-ilmi-0065.000, September 1996, Section 9 ATM Forum, ATM User-Network Interface Signalling Specification, Version 4.0 (UNI 4.0), af-sig-0061.000, June 1996, Section 3"


class AtmInterfaceType(TextualConvention, Integer32):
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
              7,
              8,
              9,
              10,
              11,
              12,
              13)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("autoConfig", 2),
          ("ituDss2", 3),
          ("atmfUni3Dot0", 4),
          ("atmfUni3Dot1", 5),
          ("atmfUni4Dot0", 6),
          ("atmfIispUni3Dot0", 7),
          ("atmfIispUni3Dot1", 8),
          ("atmfIispUni4Dot0", 9),
          ("atmfPnni1Dot0", 10),
          ("atmfBici2Dot0", 11),
          ("atmfUniPvcOnly", 12),
          ("atmfNniPvcOnly", 13))
    )

    if mibBuilder.loadTexts:
        description = "The connection setup procedures used for the identified interface. Other: Connection setup procedures other than those listed below. Auto-configuration: Indicates that the connection setup procedures are to be determined dynamically, or that determination has not yet been completed. One such mechanism is via ATM Forum ILMI auto-configuration procedures. ITU-T DSS2: - ITU-T Recommendation Q.2931, Broadband Integrated Service Digital Network (B-ISDN) Digital Subscriber Signalling System No.2 (DSS2) User-Network Interface (UNI) Layer 3 Specification for Basic Call/Connection Control (September 1994) - ITU-T Draft Recommendation Q.2961, B-ISDN DSS 2 Support of Additional Traffic Parameters (May 1995) - ITU-T Draft Recommendation Q.2971, B-ISDN DSS 2 User Network Interface Layer 3 Specification for Point-to-multipoint Call/connection Control (May 1995) ATM Forum UNI 3.0: ATM Forum, ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, (1994). ATM Forum UNI 3.1: ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, (November 1994). ATM Forum UNI Signalling 4.0: ATM Forum, ATM User-Network Interface (UNI) Signalling Specification Version 4.0, af-sig-0061.000 (June 1996). ATM Forum IISP (based on UNI 3.0 or UNI 3.1) : Interim Inter-switch Signaling Protocol (IISP) Specification, Version 1.0, af-pnni-0026.000, (December 1994). ATM Forum PNNI 1.0 : ATM Forum, Private Network-Network Interface Specification, Version 1.0, af-pnni-0055.000, (March 1996). ATM Forum B-ICI: ATM Forum, B-ICI Specification, Version 2.0, af-bici-0013.002, (November 1995). ATM Forum UNI PVC Only: An ATM Forum compliant UNI with the signalling disabled. ATM Forum NNI PVC Only: An ATM Forum compliant NNI with the signalling disabled."


class AtmServiceCategory(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("cbr", 2),
          ("rtVbr", 3),
          ("nrtVbr", 4),
          ("abr", 5),
          ("ubr", 6))
    )

    if mibBuilder.loadTexts:
        description = "The service category for a connection."
    if mibBuilder.loadTexts:
        reference = "ATM Forum Traffic Management Specification, Version 4.0, af-tm-0056.000, June 1996."


class AtmSigDescrParamIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The value of this object identifies a row in the atmSigDescrParamTable. The value 0 signifies that none of the signalling parameters defined in the atmSigDescrParamTable are applicable."


class AtmTrafficDescrParamIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The value of this object identifies a row in the atmTrafficDescrParamTable. The value 0 signifies that no row has been identified."


class AtmVcIdentifier(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "The VCI value for a VCL. The maximum VCI value cannot exceed the value allowable by atmInterfaceMaxVciBits defined in ATM-MIB."


class AtmVpIdentifier(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )

    if mibBuilder.loadTexts:
        description = "The VPI value for a VPL or VCL. The value VPI=0 is only allowed for a VCL. For ATM UNIs supporting VPCs the VPI value ranges from 0 to 255. The VPI value 0 is supported for ATM UNIs conforming to the ATM Forum UNI 4.0 Annex 8 (Virtual UNIs) specification. For ATM UNIs supporting VCCs the VPI value ranges from 0 to 255. For ATM NNIs the VPI value ranges from 0 to 4095. The maximum VPI value cannot exceed the value allowable by atmInterfaceMaxVpiBits defined in ATM-MIB."


class AtmVorXAdminStatus(TextualConvention, Integer32):
    status = "current"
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

    if mibBuilder.loadTexts:
        description = "The value determines the desired administrative status of a virtual link or cross-connect. The up and down states indicate that the traffic flow is enabled or disabled respectively on the virtual link or cross-connect."


class AtmVorXLastChange(TextualConvention, TimeTicks):
    status = "current"
    if mibBuilder.loadTexts:
        description = "The value of MIB II's sysUpTime at the time a virtual link or cross-connect entered its current operational state. If the current state was entered prior to the last re-initialization of the agent then this object contains a zero value."


class AtmVorXOperStatus(TextualConvention, Integer32):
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
        *(("up", 1),
          ("down", 2),
          ("unknown", 3))
    )

    if mibBuilder.loadTexts:
        description = "The value determines the operational status of a virtual link or cross-connect. The up and down states indicate that the traffic flow is enabled or disabled respectively on the virtual link or cross-connect. The unknown state indicates that the state of it cannot be determined. The state will be down or unknown if the supporting ATM interface(s) is down or unknown respectively."


# MIB Managed Objects in the order of their OIDs

_AtmTrafficDescriptorTypes_ObjectIdentity = ObjectIdentity
atmTrafficDescriptorTypes = _AtmTrafficDescriptorTypes_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1)
)
_AtmNoTrafficDescriptor_ObjectIdentity = ObjectIdentity
atmNoTrafficDescriptor = _AtmNoTrafficDescriptor_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 1)
)
if mibBuilder.loadTexts:
    atmNoTrafficDescriptor.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmNoTrafficDescriptor.setDescription("This identifies the no ATM traffic descriptor type. Parameters 1, 2, 3, 4, and 5 are not used. This traffic descriptor type can be used for best effort traffic.")
_AtmNoClpNoScr_ObjectIdentity = ObjectIdentity
atmNoClpNoScr = _AtmNoClpNoScr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 2)
)
if mibBuilder.loadTexts:
    atmNoClpNoScr.setStatus("current")
if mibBuilder.loadTexts:
    atmNoClpNoScr.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994.")
if mibBuilder.loadTexts:
    atmNoClpNoScr.setDescription("This traffic descriptor type is for no CLP and no Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: not used Parameter 3: not used Parameter 4: not used Parameter 5: not used.")
_AtmClpNoTaggingNoScr_ObjectIdentity = ObjectIdentity
atmClpNoTaggingNoScr = _AtmClpNoTaggingNoScr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 3)
)
if mibBuilder.loadTexts:
    atmClpNoTaggingNoScr.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmClpNoTaggingNoScr.setDescription("This traffic descriptor is for CLP without tagging and no Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: peak cell rate in cells/second for CLP=0 traffic Parameter 3: not used Parameter 4: not used Parameter 5: not used.")
_AtmClpTaggingNoScr_ObjectIdentity = ObjectIdentity
atmClpTaggingNoScr = _AtmClpTaggingNoScr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 4)
)
if mibBuilder.loadTexts:
    atmClpTaggingNoScr.setStatus("deprecated")
if mibBuilder.loadTexts:
    atmClpTaggingNoScr.setDescription("This traffic descriptor is for CLP with tagging and no Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: peak cell rate in cells/second for CLP=0 traffic, excess tagged as CLP=1 Parameter 3: not used Parameter 4: not used Parameter 5: not used.")
_AtmNoClpScr_ObjectIdentity = ObjectIdentity
atmNoClpScr = _AtmNoClpScr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 5)
)
if mibBuilder.loadTexts:
    atmNoClpScr.setStatus("current")
if mibBuilder.loadTexts:
    atmNoClpScr.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994.")
if mibBuilder.loadTexts:
    atmNoClpScr.setDescription("This traffic descriptor type is for no CLP with Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: sustainable cell rate in cells/second for CLP=0+1 traffic Parameter 3: maximum burst size in cells Parameter 4: not used Parameter 5: not used.")
_AtmClpNoTaggingScr_ObjectIdentity = ObjectIdentity
atmClpNoTaggingScr = _AtmClpNoTaggingScr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 6)
)
if mibBuilder.loadTexts:
    atmClpNoTaggingScr.setStatus("current")
if mibBuilder.loadTexts:
    atmClpNoTaggingScr.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994.")
if mibBuilder.loadTexts:
    atmClpNoTaggingScr.setDescription("This traffic descriptor type is for CLP with Sustained Cell Rate and no tagging. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: sustainable cell rate in cells/second for CLP=0 traffic Parameter 3: maximum burst size in cells Parameter 4: not used Parameter 5: not used.")
_AtmClpTaggingScr_ObjectIdentity = ObjectIdentity
atmClpTaggingScr = _AtmClpTaggingScr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 7)
)
if mibBuilder.loadTexts:
    atmClpTaggingScr.setStatus("current")
if mibBuilder.loadTexts:
    atmClpTaggingScr.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994.")
if mibBuilder.loadTexts:
    atmClpTaggingScr.setDescription("This traffic descriptor type is for CLP with tagging and Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: sustainable cell rate in cells/second for CLP=0 traffic, excess tagged as CLP=1 Parameter 3: maximum burst size in cells Parameter 4: not used Parameter 5: not used.")
_AtmClpNoTaggingMcr_ObjectIdentity = ObjectIdentity
atmClpNoTaggingMcr = _AtmClpNoTaggingMcr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 8)
)
if mibBuilder.loadTexts:
    atmClpNoTaggingMcr.setStatus("current")
if mibBuilder.loadTexts:
    atmClpNoTaggingMcr.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994.")
if mibBuilder.loadTexts:
    atmClpNoTaggingMcr.setDescription("This traffic descriptor type is for CLP with Minimum Cell Rate and no tagging. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: CDVT in tenths of microseconds Parameter 3: minimum cell rate in cells/second Parameter 4: unused Parameter 5: unused.")
_AtmClpTransparentNoScr_ObjectIdentity = ObjectIdentity
atmClpTransparentNoScr = _AtmClpTransparentNoScr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 9)
)
if mibBuilder.loadTexts:
    atmClpTransparentNoScr.setStatus("current")
if mibBuilder.loadTexts:
    atmClpTransparentNoScr.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994. ATM Forum, Traffic Management Specification, Version 4.0, af-tm-0056.000, June 1996.")
if mibBuilder.loadTexts:
    atmClpTransparentNoScr.setDescription("This traffic descriptor type is for the CLP- transparent model and no Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: CDVT in tenths of microseconds Parameter 3: not used Parameter 4: not used Parameter 5: not used. This traffic descriptor type is applicable to connections following the CBR.1 conformance definition. Connections specifying this traffic descriptor type will be rejected at UNI 3.0 or UNI 3.1 interfaces. For a similar traffic descriptor type that can be accepted at UNI 3.0 and UNI 3.1 interfaces, see atmNoClpNoScr.")
_AtmClpTransparentScr_ObjectIdentity = ObjectIdentity
atmClpTransparentScr = _AtmClpTransparentScr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 10)
)
if mibBuilder.loadTexts:
    atmClpTransparentScr.setStatus("current")
if mibBuilder.loadTexts:
    atmClpTransparentScr.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994. ATM Forum, Traffic Management Specification, Version 4.0, af-tm-0056.000, June 1996.")
if mibBuilder.loadTexts:
    atmClpTransparentScr.setDescription("This traffic descriptor type is for the CLP- transparent model with Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: sustainable cell rate in cells/second for CLP=0+1 traffic Parameter 3: maximum burst size in cells Parameter 4: CDVT in tenths of microseconds Parameter 5: not used. This traffic descriptor type is applicable to connections following the VBR.1 conformance definition. Connections specifying this traffic descriptor type will be rejected at UNI 3.0 or UNI 3.1 interfaces. For a similar traffic descriptor type that can be accepted at UNI 3.0 and UNI 3.1 interfaces, see atmNoClpScr.")
_AtmNoClpTaggingNoScr_ObjectIdentity = ObjectIdentity
atmNoClpTaggingNoScr = _AtmNoClpTaggingNoScr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 11)
)
if mibBuilder.loadTexts:
    atmNoClpTaggingNoScr.setStatus("current")
if mibBuilder.loadTexts:
    atmNoClpTaggingNoScr.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994. ATM Forum, Traffic Management Specification, Version 4.0, af-tm-0056.000, June 1996.")
if mibBuilder.loadTexts:
    atmNoClpTaggingNoScr.setDescription("This traffic descriptor type is for no CLP with tagging and no Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: CDVT in tenths of microseconds Parameter 3: not used Parameter 4: not used Parameter 5: not used. This traffic descriptor type is applicable to connections following the UBR.2 conformance definition .")
_AtmNoClpNoScrCdvt_ObjectIdentity = ObjectIdentity
atmNoClpNoScrCdvt = _AtmNoClpNoScrCdvt_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 12)
)
if mibBuilder.loadTexts:
    atmNoClpNoScrCdvt.setStatus("current")
if mibBuilder.loadTexts:
    atmNoClpNoScrCdvt.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994. ATM Forum, Traffic Management Specification, Version 4.0, af-tm-0056.000, June 1996.")
if mibBuilder.loadTexts:
    atmNoClpNoScrCdvt.setDescription("This traffic descriptor type is for no CLP and no Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: CDVT in tenths of microseconds Parameter 3: not used Parameter 4: not used Parameter 5: not used. This traffic descriptor type is applicable to CBR connections following the UNI 3.0/3.1 conformance definition for PCR CLP=0+1. These CBR connections differ from CBR.1 connections in that the CLR objective applies only to the CLP=0 cell flow. This traffic descriptor type is also applicable to connections following the UBR.1 conformance definition.")
_AtmNoClpScrCdvt_ObjectIdentity = ObjectIdentity
atmNoClpScrCdvt = _AtmNoClpScrCdvt_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 13)
)
if mibBuilder.loadTexts:
    atmNoClpScrCdvt.setStatus("current")
if mibBuilder.loadTexts:
    atmNoClpScrCdvt.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994. ATM Forum, Traffic Management Specification, Version 4.0, af-tm-0056.000, June 1996.")
if mibBuilder.loadTexts:
    atmNoClpScrCdvt.setDescription("This traffic descriptor type is for no CLP with Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: sustainable cell rate in cells/second for CLP=0+1 traffic Parameter 3: maximum burst size in cells Parameter 4: CDVT in tenths of microseconds Parameter 5: not used. This traffic descriptor type is applicable to VBR connections following the UNI 3.0/3.1 conformance definition for PCR CLP=0+1 and SCR CLP=0+1. These VBR connections differ from VBR.1 connections in that the CLR objective applies only to the CLP=0 cell flow.")
_AtmClpNoTaggingScrCdvt_ObjectIdentity = ObjectIdentity
atmClpNoTaggingScrCdvt = _AtmClpNoTaggingScrCdvt_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 14)
)
if mibBuilder.loadTexts:
    atmClpNoTaggingScrCdvt.setStatus("current")
if mibBuilder.loadTexts:
    atmClpNoTaggingScrCdvt.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994. ATM Forum, Traffic Management Specification, Version 4.0, af-tm-0056.000, June 1996.")
if mibBuilder.loadTexts:
    atmClpNoTaggingScrCdvt.setDescription("This traffic descriptor type is for CLP with Sustained Cell Rate and no tagging. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: sustainable cell rate in cells/second for CLP=0 traffic Parameter 3: maximum burst size in cells Parameter 4: CDVT in tenths of microseconds Parameter 5: not used. This traffic descriptor type is applicable to connections following the VBR.2 conformance definition.")
_AtmClpTaggingScrCdvt_ObjectIdentity = ObjectIdentity
atmClpTaggingScrCdvt = _AtmClpTaggingScrCdvt_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 1, 1, 15)
)
if mibBuilder.loadTexts:
    atmClpTaggingScrCdvt.setStatus("current")
if mibBuilder.loadTexts:
    atmClpTaggingScrCdvt.setReference("ATM Forum,ATM User-Network Interface, Version 3.0 (UNI 3.0) Specification, 1994. ATM Forum, ATM User-Network Interface, Version 3.1 (UNI 3.1) Specification, November 1994. ATM Forum, Traffic Management Specification, Version 4.0, af-tm-0056.000, June 1996.")
if mibBuilder.loadTexts:
    atmClpTaggingScrCdvt.setDescription("This traffic descriptor type is for CLP with tagging and Sustained Cell Rate. The use of the parameter vector for this type: Parameter 1: peak cell rate in cells/second for CLP=0+1 traffic Parameter 2: sustainable cell rate in cells/second for CLP=0 traffic, excess tagged as CLP=1 Parameter 3: maximum burst size in cells Parameter 4: CDVT in tenths of microseconds Parameter 5: not used. This traffic descriptor type is applicable to connections following the VBR.3 conformance definition.")
_AtmObjectIdentities_ObjectIdentity = ObjectIdentity
atmObjectIdentities = _AtmObjectIdentities_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 37, 3, 1)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ATM-TC-MIB",
    **{"AtmAddr": AtmAddr,
       "AtmConnCastType": AtmConnCastType,
       "AtmConnKind": AtmConnKind,
       "AtmIlmiNetworkPrefix": AtmIlmiNetworkPrefix,
       "AtmInterfaceType": AtmInterfaceType,
       "AtmServiceCategory": AtmServiceCategory,
       "AtmSigDescrParamIndex": AtmSigDescrParamIndex,
       "AtmTrafficDescrParamIndex": AtmTrafficDescrParamIndex,
       "AtmVcIdentifier": AtmVcIdentifier,
       "AtmVpIdentifier": AtmVpIdentifier,
       "AtmVorXAdminStatus": AtmVorXAdminStatus,
       "AtmVorXLastChange": AtmVorXLastChange,
       "AtmVorXOperStatus": AtmVorXOperStatus,
       "atmTrafficDescriptorTypes": atmTrafficDescriptorTypes,
       "atmNoTrafficDescriptor": atmNoTrafficDescriptor,
       "atmNoClpNoScr": atmNoClpNoScr,
       "atmClpNoTaggingNoScr": atmClpNoTaggingNoScr,
       "atmClpTaggingNoScr": atmClpTaggingNoScr,
       "atmNoClpScr": atmNoClpScr,
       "atmClpNoTaggingScr": atmClpNoTaggingScr,
       "atmClpTaggingScr": atmClpTaggingScr,
       "atmClpNoTaggingMcr": atmClpNoTaggingMcr,
       "atmClpTransparentNoScr": atmClpTransparentNoScr,
       "atmClpTransparentScr": atmClpTransparentScr,
       "atmNoClpTaggingNoScr": atmNoClpTaggingNoScr,
       "atmNoClpNoScrCdvt": atmNoClpNoScrCdvt,
       "atmNoClpScrCdvt": atmNoClpScrCdvt,
       "atmClpNoTaggingScrCdvt": atmClpNoTaggingScrCdvt,
       "atmClpTaggingScrCdvt": atmClpTaggingScrCdvt,
       "atmTCMIB": atmTCMIB,
       "atmObjectIdentities": atmObjectIdentities}
)
