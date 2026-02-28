# SNMP MIB module (IEEE8021X-PAE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IEEE8021X-PAE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:31:32 2026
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

(SecySCI,) = mibBuilder.importSymbols(
    "IEEE8021-SECY-MIB",
    "SecySCI")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 MacAddress,
 PhysAddress,
 RowPointer,
 RowStatus,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ieee8021XPaeMIB = ModuleIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15)
)
if mibBuilder.loadTexts:
    ieee8021XPaeMIB.setRevisions(
        ("2009-10-01 16:50",)
    )
if mibBuilder.loadTexts:
    ieee8021XPaeMIB.setLastUpdated("200910011650Z")
if mibBuilder.loadTexts:
    ieee8021XPaeMIB.setOrganization("IEEE 802.1 Working Group")
if mibBuilder.loadTexts:
    ieee8021XPaeMIB.setContactInfo("http://grouper.ieee.org/groups/802/1/index.html")
if mibBuilder.loadTexts:
    ieee8021XPaeMIB.setDescription("The MIB module for managing the Port Access Entity (PAE) functions of IEEE 802.1X (Revision of 802.1X-2004). The PAE functions managed are summarized in Figure 12-3 of IEEE 802.1X and include EAPOL PACP support for authentication (EAP Supplicant and/or Authenticator), MACsec Key Agreement (MKA), EAPOL, and transmission and reception of network announcements. The following acronyms and definitions are used in this MIB. AN : Association Number, a number that is concatenated with a MACsec Secure Channel Identifier to identify a Secure Association (SA). Announcer : EAPOL-Announcement transmission functionality. Authenticator : An entity that facilitates authentication of other entities attached to the same LAN. CA : secure Connectivity Association: A security relationship, established and maintained by key agreement protocols, that comprises a fully connected subset of the service access points in stations attached to a single LAN that are to be supported by MACsec. CAK : secure Connectivity Association Key, a secret key possessed by members of a given CA. CKN : secure Connectivity Association Key Name (CKN), a text that identifies a CAK. Common Port : An instance of the MAC Internal Sublayer Service used by the SecY or PAC to provide transmission and reception of frames for both the Controlled and Uncontrolled Ports. Controlled Port : The access point used to provide the secure MAC Service to a client of a PAC or SecY. CP state machine : Controlled Port state machine is capable of controlling a SecY or a PAC. The CP supports interoperability with unauthenticated systems that are not port-based network access control capable, or that lack MKA. When the access controlled port is supported by a SecY, the CP is capable of controlling the SecY so as to provide unsecured connectivity to systems that implement a PAC. EAP : Extensible Authentication Protocol, RFC3748. EAPOL : EAP over LANs. KaY : Key Agreement Entity, a PAE entity responsible for MKA. Key Server : Elected by MKA, to transport a succession of SAKs, for use by MACsec, to the other member(s) of a CA. KMD : Key Management Domain, a string identifying systems that share cached CAKs. Listener : The role is to receive the network announcement parameters in the authentication process. Logon Process : The Logon Process is responsible for the managing the use of authentication credentials, for initiating use of the PAE's Supplicant and or Authenticator functionality, for deriving CAK, CKN tuples from PAE results, for maintaining PSKs (Pre-Sharing Keys), and for managing MKA instances. In the absence of successful authentication, key agreement, or support for MAC Security, the Logon Process determines whether the CP state machine should provide unauthenticated connectivity or authenticated but unsecured connectivity. MKA : MACsec Key Agreement protocol allows PAEs, each associated with a port that is an authenticated member of a secure connectivity association (CA) or a potential CA, to discover other PAEs attached to the same LAN, to confirm mutual possession of a CAK and hence to prove a past mutual authentication, to agree the secret keys (SAKs) used by MACsec for symmetric shared key cryptography, and to ensure that the data protected by MACsec has not been delayed. MKPDU : MACsec Key Agreement Protocol Data Unit. MPDU : MAC Protocol Data Unit. NID : Network Identity, a UTF-8 string identifying an network or network service. PAE : Port Access Entity, the protocol entity associated with a Port. It can support the protocol functionality associated with the Authenticator, the Supplicant, or both. PAC : Port Access Controller, a protocol-less shim that provides control over frame transmission and reception by clients attached to its Controlled Port, and uses the MAC Service provided by a Common Port. The access control decision is made by the PAE, typically taking into account the success or failure of mutual authentication and authorization of the PAE's peer(s), and is communicated by the PAE using the LMI to set the PAC's Controlled Port enabled/disable. Two different interfaces 'Controlled Port' and 'Uncontrolled Port', are associated with a PAC, and that for each instance of a PAC, two ifTable rows (one for each interface) run on top of an ifTable row representing the 'Common Port' interface, such as a row with ifType = 'ethernetCsmacd(6)'. For example : ----------------------------------------------------------- | | | | Controlled Port | Uncontrolled Port | | Interface | Interface | | (ifEntry = j) | (ifEntry = k) | | (ifType = | (ifType = | | macSecControlledIF(231)) | macSecUncontrolledIF(232))| | | | |---------------------------------------------------------| | | | Physical Interface | | (ifEntry = i) | | (ifType = ethernetCsmacd(6)) | |_________________________________________________________| i, j, k are ifIndex to indicate an interface stack in the ifTable. Figure : PAC Interface Stack The 'Controlled Port' is the service point to provide one instance of the secure MAC service in a PAC. The 'Uncontrolled Port' is the service point to provide one instance of the insecure MAC service in a PAC. PACP : Port Access Controller Protocol. Port Identifier : A 16-bit number that is unique within the scope of the address of the port. Real Port : Indicates the PAE is for a real port. A port that is not created on demand by the mechanisms specified in this standard, but that can transmit and receive frames for one or more virtual ports. SC : Secure Channel, a security relationship used to provide security guarantees for frames transmitted from one member of a CA to the others. An SC is supported by a sequence of SAs thus allowing the periodic use of fresh keys without terminating the relationship. SA : Secure Association, a security relationship that provides security guarantees for frames transmitted from one member of a CA to the others. Each SA is supported by a single secret key, or a single set of keys where the cryptographic operations used to protect one frame require more than one key. SAK : Secure Association key, the secret key used by an SA. SCI : Secure Channel Identifier, a globally unique identifier for a secure channel, comprising a globally unique MAC Address and a Port Identifier, unique within the system allocated that address. secured connectivity : Data transfer between two or 'Controlled Ports' that is protected by MACsec. SecY : MAC Security Entity, the entity that operates the MAC Security protocol within a system. Supplicant : An entity at one end of a point-to-point LAN segment that seeks to be authenticated by an Authenticator attached to the other end of that link. Uncontrolled Port : The access point used to provide the insecure MAC Service to a client of a SecY or PAC. Virtual Port : Indicates the PAE is for a virtual port. A MAC Service or Internal Sublayer service access point that is created on demand. Virtual ports can be used to provide separate secure connectivity associations over the same LAN.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Ieee8021XPaeCKN(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates the CAK name to identify the Connectivity Association Key (CAK) which is the root key in the MACsec Key Agreement key hierarchy. All potential members of the CA use the same CKN."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 5.4, Clause 9.3.1, Clause 6.2"


class Ieee8021XPaeCKNOrNull(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates the CAK name to identify the Connectivity Association Key (CAK) which is the root key in the MACsec Key Agreement key hierarchy. All potential members of the CA use the same CKN. If this is a zero length value, then the NULL string means CKN information is applicable."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 5.4, Clause 9.3.1, Clause 6.2"


class Ieee8021XPaeKMD(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 253),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates a Key Management Domain (KMD). KMD is a string of UTF-8 characters that names the transmitting authenticator's key management domain."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 12.6"


class Ieee8021XPaeNID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates a Network Identifier (NID). Each network is identified by a NID, a UTF-8 string used by network attached systems to select a network profile."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 12.6, Clause 10.1"


class Ieee8021XPaeNIDOrNull(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates a Network Identifier (NID). Each network is identified by a NID, a UTF-8 string used by network attached systems to select a network profile. If this is a zero length value, then the NULL string for NID information is applicable."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 12.6, Clause 10.1"


class Ieee8021XMkaKeyServerPriority(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1

    if mibBuilder.loadTexts:
        description = "This textual convention indicates a Key Server priority information. Each MKA participant encodes a Key Server Priority, an 8-bit integer, in each MKPDU. Each participant selects the live participant advertising the highest priority as its Key Server provided that participant has not selected another as its Key Server or is unwilling to act as the Key Server. If a Key Server cannot be selected SAKs are not distributed. In the event of a tie for highest priority Key Server, the member with the highest priority SCI is chosen. For consistency with other uses of the SCI's MAC Address component as a priority, numerically lower values of the Key Server Priority and SCI are accorded the highest priority. The Table 9-2 contains recommendations for the use of priority values for various system roles. Participants that will never act as a Key Server should advertise priority 0xFF."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 9.5, Table 9-2"


class Ieee8021XMkaMI(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(12, 12),
    )
    fixed_length = 12

    if mibBuilder.loadTexts:
        description = "This textual convention indicates a Member Identifier (MI). The MI is a 96-bit random value chosen when the MKA Instance begins, used with a 32-bit MN to protect against replay attacks and to record liveliness in the Live Peers List or potential liveliness in the Potential Peers List. If the MN wraps, a new random MI value is chosen and the MN begins again at 1."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 9.4.2"


class Ieee8021XMkaMN(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483648),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates a Member Number (MN). The MN is a 32-bit value which begins at 1 and increases for each MKPDU transmitted. It is used with the MI to protect against replay attacks and to record liveliness in the Live Peers List or potential liveliness in the Potential Peers List. If the MN wraps, a new random MI value is chosen and the MN begins again at a value of 1."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 9.4.2"


class Ieee8021XMkaKN(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483648),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates a Key Number (KN) used in MKA. The MN is a 32-bit integer assigned by that Key Server (sequentially, beginning with 1)."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 9.8"


class Ieee8021XPaeNIDCapabilites(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("eap", 0),
          ("eapMka", 1),
          ("eapMkaMacSec", 2),
          ("mka", 3),
          ("mkaMacSec", 4),
          ("higherLayer", 5),
          ("higherLayerFallback", 6),
          ("vendorSpecific", 7))
    )
    if mibBuilder.loadTexts:
        description = "This textual convention indicates the combinations of authentication and protection capabilities supported for a NID. Any set of these combinations can be supported."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 10.1, Table 11-8"


class Ieee8021XPaeNIDAccessStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noAccess", 0),
          ("remedialAccess", 1),
          ("restrictedAccess", 2),
          ("expectedAccess", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates the transmitter's Controlled Port operational status and current level of access resulting from authentication and the consequent authorization controls applied by that port's clients. 'noAccess' : Other than to authentication services, and to services announced as available in the absence of authentication (unauthenticated). 'remedialAccess' : The access granted is severely limited, possibly to remedial services. 'restrictedAccess' : The Controlled Port is operational, but restrictions have been applied by the network that can limit access to some resources. 'expectedAccess' : The Controlled Port is operational, and access provided is as expected for successful authentication and authorization for the NID."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 10.1, Table 11-8"


class Ieee8021XPaeNIDUnauthenticatedStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noAccess", 0),
          ("fallbackAccess", 1),
          ("limitedAccess", 2),
          ("openAccess", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates the access capabilities of the port's clients without authentication. 'noAccess' : Other than to authentication services (see Ieee8021XPaeNIDCapabilites information. 'fallbackAccess' : Limited access can be provided after authentication failure. 'limitedAccess' : Immediate limited access is available without authentication. 'openAccess' : Immediate access is available without authentication."
    if mibBuilder.loadTexts:
        reference = "IEEE 802.1X Clause 10.1, Table 11-8"


# MIB Managed Objects in the order of their OIDs

_Ieee8021XPaeMIBNotifications_ObjectIdentity = ObjectIdentity
ieee8021XPaeMIBNotifications = _Ieee8021XPaeMIBNotifications_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 0)
)
_Ieee8021XPaeMIBObjects_ObjectIdentity = ObjectIdentity
ieee8021XPaeMIBObjects = _Ieee8021XPaeMIBObjects_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 1)
)
_Ieee8021XPaeSystem_ObjectIdentity = ObjectIdentity
ieee8021XPaeSystem = _Ieee8021XPaeSystem_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1)
)
_Ieee8021XPaeSysAccessControl_Type = TruthValue
_Ieee8021XPaeSysAccessControl_Object = MibScalar
ieee8021XPaeSysAccessControl = _Ieee8021XPaeSysAccessControl_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 1),
    _Ieee8021XPaeSysAccessControl_Type()
)
ieee8021XPaeSysAccessControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XPaeSysAccessControl.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeSysAccessControl.setReference("IEEE 802.1X Clause 12.9.1, Figure 12-3 PAE System.systemAccessControl")
if mibBuilder.loadTexts:
    ieee8021XPaeSysAccessControl.setDescription("This object enables or disables port-based network access control for all the system's ports. Setting this control object to 'false' causes the following actions : . Deletes any virtual ports previously instantiated. . Terminates authentication exchanges and MKA instances' operation. . Each real port PAE behaves as if no virtual ports created. . All the PAEs' Supplicant, Authenticator, and KaY are disabled. . Logon Process(es) behave as if the object ieee8021XNidUnauthAllowed was 'immediate'. . Announcements can be transmitted, both periodically and in response to announcement requests (conveyed by EAPOL-Starts or EAPOL-Announcement-Reqs) but are sent with a single NULL NID. . Objects announcementAccessStatus and announceAccessStatus have the 'noAccess' value, announcementAccessRequested is 'false', object announcementUnauthAccess has the 'openAccess' value. The control variable settings for each real port PAE in the ieee8021XPaePortTable are unaffected, and will be used once the object is set to 'true'. This configured value for this object shall be stored in persistent memory and remain unchanged across a re-initialization of the management system of the entity.")
_Ieee8021XPaeSysAnnouncements_Type = TruthValue
_Ieee8021XPaeSysAnnouncements_Object = MibScalar
ieee8021XPaeSysAnnouncements = _Ieee8021XPaeSysAnnouncements_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 2),
    _Ieee8021XPaeSysAnnouncements_Type()
)
ieee8021XPaeSysAnnouncements.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XPaeSysAnnouncements.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeSysAnnouncements.setReference("IEEE 802.1X Clause 12.9.1, Figure 12-3 PAE System.systemAnnouncements")
if mibBuilder.loadTexts:
    ieee8021XPaeSysAnnouncements.setDescription("Setting this control object to 'false' causes each PAE in this system to behave as if the PAE's Announcement functionality is disabled. The independent controls for each PAE apply if this object is 'true'. This configured value for this object shall be stored in persistent memory and remain unchanged across a re-initialization of the management system of the entity.")
_Ieee8021XPaeSysEapolVersion_Type = Unsigned32
_Ieee8021XPaeSysEapolVersion_Object = MibScalar
ieee8021XPaeSysEapolVersion = _Ieee8021XPaeSysEapolVersion_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 3),
    _Ieee8021XPaeSysEapolVersion_Type()
)
ieee8021XPaeSysEapolVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaeSysEapolVersion.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeSysEapolVersion.setReference("IEEE 802.1X Clause 12.9.1, Clause 11.3, Figure 12-3 PAE System.eapolProtocolVersion")
if mibBuilder.loadTexts:
    ieee8021XPaeSysEapolVersion.setDescription("The EAPOL protocol version for this system.")
_Ieee8021XPaeSysMkaVersion_Type = Unsigned32
_Ieee8021XPaeSysMkaVersion_Object = MibScalar
ieee8021XPaeSysMkaVersion = _Ieee8021XPaeSysMkaVersion_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 4),
    _Ieee8021XPaeSysMkaVersion_Type()
)
ieee8021XPaeSysMkaVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaeSysMkaVersion.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeSysMkaVersion.setReference("IEEE 802.1X Clause 12.9.1")
if mibBuilder.loadTexts:
    ieee8021XPaeSysMkaVersion.setDescription("The MKA protocol version for this system.")
_Ieee8021XPaePortTable_Object = MibTable
ieee8021XPaePortTable = _Ieee8021XPaePortTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ieee8021XPaePortTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortTable.setReference("802.1X Clause 12.9.2, Figure 12-3 PAE")
if mibBuilder.loadTexts:
    ieee8021XPaePortTable.setDescription("A table of system level information for each port supported by the Port Access Entity. An entry appears in this table for each port of this system. For the writeable objects in this table, the configured value shall be stored in persistent memory and remain unchanged across a re-initialization of the management system of the entity.")
_Ieee8021XPaePortEntry_Object = MibTableRow
ieee8021XPaePortEntry = _Ieee8021XPaePortEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1)
)
ieee8021XPaePortEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
)
if mibBuilder.loadTexts:
    ieee8021XPaePortEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortEntry.setDescription("The Port number, protocol version, and initialization control for a Port. If the PAE has been dynamically instantiated to support an existing or potential virtual port, the Uncontrolled Port interface and Controlled Port interface are allocated by the real port's PAE.")
_Ieee8021XPaePortNumber_Type = InterfaceIndex
_Ieee8021XPaePortNumber_Object = MibTableColumn
ieee8021XPaePortNumber = _Ieee8021XPaePortNumber_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 1),
    _Ieee8021XPaePortNumber_Type()
)
ieee8021XPaePortNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ieee8021XPaePortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortNumber.setReference("802.1X Clause 12.9.2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortNumber.setDescription("An interface index indicates the port number associated with this port. Each PAE is uniquely identified by a port number. The port number used is unique amongst all port numbers for the system, and directly or indirectly identifies the Uncontrolled Port that supports the PAE. If the PAE indicates a real port, ieee8021XPaePortType object in the same row is 'realPort', the port number shall be the same as the ieee8021XPaeCommonPortNumber object in the same row for the associated PAC or SecY. If the PAE indicates a virtual port, ieee8021XPaePortType object in the same row is 'virtualPort', this port number should be the same as the uncontrolledPortNumber object in the same row for the associated PAC or SecY.")


class _Ieee8021XPaePortType_Type(Integer32):
    """Custom type ieee8021XPaePortType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("realPort", 1),
          ("virtualPort", 2))
    )


_Ieee8021XPaePortType_Type.__name__ = "Integer32"
_Ieee8021XPaePortType_Object = MibTableColumn
ieee8021XPaePortType = _Ieee8021XPaePortType_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 2),
    _Ieee8021XPaePortType_Type()
)
ieee8021XPaePortType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortType.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortType.setReference("802.1X Clause 12.9.2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortType.setDescription("The port type of the PAE. realPort(1) : indicates the PAE is for a real port. virtualPort(2) : indicates the PAE is for a virtual port.")
_Ieee8021XPaeControlledPortNumber_Type = InterfaceIndex
_Ieee8021XPaeControlledPortNumber_Object = MibTableColumn
ieee8021XPaeControlledPortNumber = _Ieee8021XPaeControlledPortNumber_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 3),
    _Ieee8021XPaeControlledPortNumber_Type()
)
ieee8021XPaeControlledPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaeControlledPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeControlledPortNumber.setReference("802.1X Clause 12.9.2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaeControlledPortNumber.setDescription("An interface index indicates the port number associated with PAC or SecY's Controlled Port.")
_Ieee8021XPaeUncontrolledPortNumber_Type = InterfaceIndex
_Ieee8021XPaeUncontrolledPortNumber_Object = MibTableColumn
ieee8021XPaeUncontrolledPortNumber = _Ieee8021XPaeUncontrolledPortNumber_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 4),
    _Ieee8021XPaeUncontrolledPortNumber_Type()
)
ieee8021XPaeUncontrolledPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaeUncontrolledPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeUncontrolledPortNumber.setReference("802.1X Clause 12.9.2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaeUncontrolledPortNumber.setDescription("An interface index indicates the port number associated with PAC or SecY's Uncontrolled Port. If the PAE supports a real port, this port number can be the same as the ieee8021XPaeCommonPortNumber object in the same row, otherwise it shall not be the same.")
_Ieee8021XPaeCommonPortNumber_Type = InterfaceIndex
_Ieee8021XPaeCommonPortNumber_Object = MibTableColumn
ieee8021XPaeCommonPortNumber = _Ieee8021XPaeCommonPortNumber_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 5),
    _Ieee8021XPaeCommonPortNumber_Type()
)
ieee8021XPaeCommonPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaeCommonPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeCommonPortNumber.setReference("802.1X Clause 12.9.2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaeCommonPortNumber.setDescription("An interface index indicates the port number associated with PAC or SecY's 'Common Port'. All the virtual ports created for a given real port share the same 'Common Port' and ieee8021XPaeCommonPortNumber in the same row.")
_Ieee8021XPaePortInitialize_Type = TruthValue
_Ieee8021XPaePortInitialize_Object = MibTableColumn
ieee8021XPaePortInitialize = _Ieee8021XPaePortInitialize_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 6),
    _Ieee8021XPaePortInitialize_Type()
)
ieee8021XPaePortInitialize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XPaePortInitialize.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortInitialize.setReference("802.1X Clause 12.9.3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortInitialize.setDescription("The initialization control for this Port. Setting this object 'true' causes the Port to be reinitialized, terminating (and potentially restarting) authentication exchanges and MKA operation. If the port is a real port, any virtual ports previously instantiated are deleted. Virtual ports can be reinstantiated through normal protocol operation. The object value reverts to 'false' once initialization has completed.")


class _Ieee8021XPaePortCapabilities_Type(Bits):
    """Custom type ieee8021XPaePortCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("suppImplemented", 0),
          ("authImplemented", 1),
          ("mkaImplemented", 2),
          ("macsecImplemented", 3),
          ("announcementsImplemented", 4),
          ("listenerImplemented", 5),
          ("virtualPortsImplemented", 6))
    )

_Ieee8021XPaePortCapabilities_Type.__name__ = "Bits"
_Ieee8021XPaePortCapabilities_Object = MibTableColumn
ieee8021XPaePortCapabilities = _Ieee8021XPaePortCapabilities_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 7),
    _Ieee8021XPaePortCapabilities_Type()
)
ieee8021XPaePortCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortCapabilities.setReference("802.1X Clause 12.9.2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortCapabilities.setDescription("The capabilities of this PAE port. 'suppImplemented' : A PACP EAP supplicant functions are implemented in this PAE if this bit is on. 'authImplemented' : A PACP EAP authenticator functions are implemented in this PAE if this bit is on. 'mkaImplemented' : The KaY MKA functions are implemented in this PAE if this bit is on. 'macsecImplemented' : The MACsec functions in the Controlled Port are implemented in this PAE if this bit is on. 'announcementsImplemented' : The EAPOL announcement can be sent in this PAE if this bit is on. 'listenerImplemented' : This PAE can receive EAPOL announcement if this bit is on. 'virtualPortsImplemented' : Virtual Port functions are implemented in this PAE if this bit is on.")
_Ieee8021XPaePortVirtualPortsEnable_Type = TruthValue
_Ieee8021XPaePortVirtualPortsEnable_Object = MibTableColumn
ieee8021XPaePortVirtualPortsEnable = _Ieee8021XPaePortVirtualPortsEnable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 8),
    _Ieee8021XPaePortVirtualPortsEnable_Type()
)
ieee8021XPaePortVirtualPortsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XPaePortVirtualPortsEnable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortVirtualPortsEnable.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortVirtualPortsEnable.setDescription("Enable or disable to Virtual Ports function for this Real Port PAE, the object ieee8021XPaePortType in the same row has the value 'realPort'. If this PAE is not a Real Port, this object should be read only and returns 'false'. This object will be read only and returns 'false' if the value of the object ieee8021XPaePortCapabilities in the same row has the bit 'virtualPortsImplemented' off.")
_Ieee8021XPaePortMaxVirtualPorts_Type = Unsigned32
_Ieee8021XPaePortMaxVirtualPorts_Object = MibTableColumn
ieee8021XPaePortMaxVirtualPorts = _Ieee8021XPaePortMaxVirtualPorts_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 9),
    _Ieee8021XPaePortMaxVirtualPorts_Type()
)
ieee8021XPaePortMaxVirtualPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortMaxVirtualPorts.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortMaxVirtualPorts.setReference("802.1X Clause 12.9.2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortMaxVirtualPorts.setDescription("The maximum number of virtual ports can be supported in this port.")
_Ieee8021XPaePortCurrentVirtualPorts_Type = Gauge32
_Ieee8021XPaePortCurrentVirtualPorts_Object = MibTableColumn
ieee8021XPaePortCurrentVirtualPorts = _Ieee8021XPaePortCurrentVirtualPorts_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 10),
    _Ieee8021XPaePortCurrentVirtualPorts_Type()
)
ieee8021XPaePortCurrentVirtualPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortCurrentVirtualPorts.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortCurrentVirtualPorts.setReference("802.1X Clause 12.9.2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortCurrentVirtualPorts.setDescription("The current number of virtual ports is running in this port.")
_Ieee8021XPaePortVirtualPortStart_Type = TruthValue
_Ieee8021XPaePortVirtualPortStart_Object = MibTableColumn
ieee8021XPaePortVirtualPortStart = _Ieee8021XPaePortVirtualPortStart_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 11),
    _Ieee8021XPaePortVirtualPortStart_Type()
)
ieee8021XPaePortVirtualPortStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortVirtualPortStart.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortVirtualPortStart.setReference("802.1X Clause 12.7, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortVirtualPortStart.setDescription("This object will be 'true' if the virtual port is created by receipt of an EAPOL-Start packet.")
_Ieee8021XPaePortVirtualPortPeerMAC_Type = MacAddress
_Ieee8021XPaePortVirtualPortPeerMAC_Object = MibTableColumn
ieee8021XPaePortVirtualPortPeerMAC = _Ieee8021XPaePortVirtualPortPeerMAC_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 12),
    _Ieee8021XPaePortVirtualPortPeerMAC_Type()
)
ieee8021XPaePortVirtualPortPeerMAC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortVirtualPortPeerMAC.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortVirtualPortPeerMAC.setReference("802.1X Clause 12.7, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortVirtualPortPeerMAC.setDescription("The source MAC address of the received EAPOL-Start if ieee8021XPaePortVirtualPortStart is set 'true'. If ieee8021XPaePortVirtualPortStart is not 'true' in the same row, the value of this object should be 00-00-00-00-00-00.")
_Ieee8021XPaePortLogonEnable_Type = TruthValue
_Ieee8021XPaePortLogonEnable_Object = MibTableColumn
ieee8021XPaePortLogonEnable = _Ieee8021XPaePortLogonEnable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 13),
    _Ieee8021XPaePortLogonEnable_Type()
)
ieee8021XPaePortLogonEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonEnable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonEnable.setReference("802.1X Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonEnable.setDescription("Enable or disable to transmit network announcement information.")
_Ieee8021XPaePortAuthenticatorEnable_Type = TruthValue
_Ieee8021XPaePortAuthenticatorEnable_Object = MibTableColumn
ieee8021XPaePortAuthenticatorEnable = _Ieee8021XPaePortAuthenticatorEnable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 14),
    _Ieee8021XPaePortAuthenticatorEnable_Type()
)
ieee8021XPaePortAuthenticatorEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortAuthenticatorEnable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortAuthenticatorEnable.setReference("802.1X Clause 8.4, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortAuthenticatorEnable.setDescription("Enable or disable to the Authenticator function in this PAE. This object will be read only and returns 'false' if the value of the object ieee8021XPaePortCapabilities in the same row has the bit 'authImplemented' Off.")
_Ieee8021XPaePortSupplicantEnable_Type = TruthValue
_Ieee8021XPaePortSupplicantEnable_Object = MibTableColumn
ieee8021XPaePortSupplicantEnable = _Ieee8021XPaePortSupplicantEnable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 15),
    _Ieee8021XPaePortSupplicantEnable_Type()
)
ieee8021XPaePortSupplicantEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortSupplicantEnable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSupplicantEnable.setReference("802.1X Clause 8.4, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSupplicantEnable.setDescription("Enable or disable to the Supplicant function in this PAE. This object will be read only and returns 'false' if the value of the object ieee8021XPaePortCapabilities in the same row has the bit 'suppImplemented' off.")
_Ieee8021XPaePortKayMkaEnable_Type = TruthValue
_Ieee8021XPaePortKayMkaEnable_Object = MibTableColumn
ieee8021XPaePortKayMkaEnable = _Ieee8021XPaePortKayMkaEnable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 16),
    _Ieee8021XPaePortKayMkaEnable_Type()
)
ieee8021XPaePortKayMkaEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XPaePortKayMkaEnable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortKayMkaEnable.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortKayMkaEnable.setDescription("Enable or disable the MKA protocol function in this PAE. This object will be read only and returns 'false' if the value of the object ieee8021XPaePortCapabilities in the same row has the bit 'mkaImplemented' off.")
_Ieee8021XPaePortAnnouncerEnable_Type = TruthValue
_Ieee8021XPaePortAnnouncerEnable_Object = MibTableColumn
ieee8021XPaePortAnnouncerEnable = _Ieee8021XPaePortAnnouncerEnable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 17),
    _Ieee8021XPaePortAnnouncerEnable_Type()
)
ieee8021XPaePortAnnouncerEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XPaePortAnnouncerEnable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortAnnouncerEnable.setReference("802.1X Clause 10.4, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortAnnouncerEnable.setDescription("Enable or disable the network Announcer function in this PAE. This object will be read only and returns 'false' if the value of the object ieee8021XPaePortCapabilities in the same row has the bit 'announcementsImplemented' off.")
_Ieee8021XPaePortListenerEnable_Type = TruthValue
_Ieee8021XPaePortListenerEnable_Object = MibTableColumn
ieee8021XPaePortListenerEnable = _Ieee8021XPaePortListenerEnable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 5, 1, 18),
    _Ieee8021XPaePortListenerEnable_Type()
)
ieee8021XPaePortListenerEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XPaePortListenerEnable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortListenerEnable.setReference("802.1X Clause 10.4, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortListenerEnable.setDescription("Enable or disable the network Listener function in this PAE. This object will be read only and returns 'false' if the value of the object ieee8021XPaePortCapabilities in the same row has the bit 'listenerImplemented' off.")
_Ieee8021XPacPortTable_Object = MibTable
ieee8021XPacPortTable = _Ieee8021XPacPortTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 6)
)
if mibBuilder.loadTexts:
    ieee8021XPacPortTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPacPortTable.setReference("IEEE 802.1X Clause 6.4, Clause 14")
if mibBuilder.loadTexts:
    ieee8021XPacPortTable.setDescription("A table of system level information for each interface supported by PAC. This table will be instantiated if the value of the object ieee8021XPaePortCapabilities in the corresponding entry of the ieee8021XPaePortTable has the bit 'macsecImplemented' off. For the writeable objects in this table, the configured value shall be stored in persistent memory and remain unchanged across a re-initialization of the management system of the entity.")
_Ieee8021XPacPortEntry_Object = MibTableRow
ieee8021XPacPortEntry = _Ieee8021XPacPortEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 6, 1)
)
ieee8021XPacPortEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPacPortControlledPortNumber"),
)
if mibBuilder.loadTexts:
    ieee8021XPacPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPacPortEntry.setDescription("An entry containing PAC management information applicable to a particular interface.")
_Ieee8021XPacPortControlledPortNumber_Type = InterfaceIndex
_Ieee8021XPacPortControlledPortNumber_Object = MibTableColumn
ieee8021XPacPortControlledPortNumber = _Ieee8021XPacPortControlledPortNumber_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 6, 1, 1),
    _Ieee8021XPacPortControlledPortNumber_Type()
)
ieee8021XPacPortControlledPortNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ieee8021XPacPortControlledPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPacPortControlledPortNumber.setReference("IEEE 802.1X Clause 6.4")
if mibBuilder.loadTexts:
    ieee8021XPacPortControlledPortNumber.setDescription("The index to identify the 'Controlled Port' interface for a PAC.")


class _Ieee8021XPacPortAdminPt2PtMAC_Type(Integer32):
    """Custom type ieee8021XPacPortAdminPt2PtMAC based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("forceTrue", 1),
          ("forceFalse", 2),
          ("auto", 3))
    )


_Ieee8021XPacPortAdminPt2PtMAC_Type.__name__ = "Integer32"
_Ieee8021XPacPortAdminPt2PtMAC_Object = MibTableColumn
ieee8021XPacPortAdminPt2PtMAC = _Ieee8021XPacPortAdminPt2PtMAC_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 6, 1, 2),
    _Ieee8021XPacPortAdminPt2PtMAC_Type()
)
ieee8021XPacPortAdminPt2PtMAC.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XPacPortAdminPt2PtMAC.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPacPortAdminPt2PtMAC.setReference("IEEE 802.1X Clause 6.4")
if mibBuilder.loadTexts:
    ieee8021XPacPortAdminPt2PtMAC.setDescription("An object to control the service connectivity to at most one other system. The ieee8021XPacPortOperPt2PtMAC indicates operational status of the service connectivity for this PAC. 'forceTrue' : allows only one service connection to the other system. 'forceFalse' : no restriction on the number of service connections to the other systems. 'auto' : means the service connectivity is determined by the service providing entity.")
_Ieee8021XPacPortOperPt2PtMAC_Type = TruthValue
_Ieee8021XPacPortOperPt2PtMAC_Object = MibTableColumn
ieee8021XPacPortOperPt2PtMAC = _Ieee8021XPacPortOperPt2PtMAC_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 1, 6, 1, 3),
    _Ieee8021XPacPortOperPt2PtMAC_Type()
)
ieee8021XPacPortOperPt2PtMAC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPacPortOperPt2PtMAC.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPacPortOperPt2PtMAC.setReference("IEEE 802.1X Clause 6.4")
if mibBuilder.loadTexts:
    ieee8021XPacPortOperPt2PtMAC.setDescription("An object to reflect the current service connectivity status. 'true' : means the service connectivity of this PAC Controlled Port provides at most one other system. 'false' : means the service connectivity of this PAC could provide more than one other system.")
_Ieee8021XPaeLogon_ObjectIdentity = ObjectIdentity
ieee8021XPaeLogon = _Ieee8021XPaeLogon_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2)
)
_Ieee8021XPaePortLogonTable_Object = MibTable
ieee8021XPaePortLogonTable = _Ieee8021XPaePortLogonTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonTable.setReference("802.1X Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonTable.setDescription("A table of system level information for each port to support the Logon Process(es) status information. This table will be instantiated if the object ieee8021XPaePortLogonEnable in the corresponding entry of the ieee8021XPaePortTable is 'true'.")
_Ieee8021XPaePortLogonEntry_Object = MibTableRow
ieee8021XPaePortLogonEntry = _Ieee8021XPaePortLogonEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 1, 1)
)
ieee8021XPaePortLogonEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
)
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonEntry.setDescription("An entry contains Logon Process status information for the PAE.")


class _Ieee8021XPaePortLogonConnectStatus_Type(Integer32):
    """Custom type ieee8021XPaePortLogonConnectStatus based on Integer32"""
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
        *(("pending", 1),
          ("unauthenticated", 2),
          ("authenticated", 3),
          ("secure", 4))
    )


_Ieee8021XPaePortLogonConnectStatus_Type.__name__ = "Integer32"
_Ieee8021XPaePortLogonConnectStatus_Object = MibTableColumn
ieee8021XPaePortLogonConnectStatus = _Ieee8021XPaePortLogonConnectStatus_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 1, 1, 1),
    _Ieee8021XPaePortLogonConnectStatus_Type()
)
ieee8021XPaePortLogonConnectStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonConnectStatus.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonConnectStatus.setReference("802.1X Clause 12.3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortLogonConnectStatus.setDescription("The Logon Process sets this variable to one of the following values, to indicate to the CP state machine if, and how, connectivity is to be provided through the Controlled Port : 'pending' : Prevent connectivity by disabling the Controlled Port of this PAE. 'unauthenticated' : Provide unsecured connectivity, enabling the Controlled Port of this PAE. 'authenticated' : Provide unsecured connectivity but with authentication, enabling Controlled Port of this PAE. 'secure' : Provide secure connectivity, using SAKs provided by the KaY (when available) and enabling Controlled Port when those keys are installed and in use.")
_Ieee8021XPaePortPortValid_Type = TruthValue
_Ieee8021XPaePortPortValid_Object = MibTableColumn
ieee8021XPaePortPortValid = _Ieee8021XPaePortPortValid_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 1, 1, 2),
    _Ieee8021XPaePortPortValid_Type()
)
ieee8021XPaePortPortValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortPortValid.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortPortValid.setReference("802.1X Clause 12.3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortPortValid.setDescription("This object will be set 'true' if Controlled Port communication is secured as specified by the MACsec.")
_Ieee8021XPaePortSessionTable_Object = MibTable
ieee8021XPaePortSessionTable = _Ieee8021XPaePortSessionTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionTable.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionTable.setDescription("A table of system level information for each port to support Logon Process(es) session information. This table maintains session statistics for its associated Controlled Port, suitable for communication to a RADIUS or other AAA server at the end of a session for accounting purpose. This table will be instantiated if the object ieee8021XPaePortLogonEnable in the corresponding entry of the ieee8021XPaePortTable is 'true'.")
_Ieee8021XPaePortSessionEntry_Object = MibTableRow
ieee8021XPaePortSessionEntry = _Ieee8021XPaePortSessionEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1)
)
ieee8021XPaePortSessionEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaeSessionControlledPortNumber"),
)
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionEntry.setDescription("An entry contains Logon Process session information for the PAE. A session, an entry, begins when the operation of Controlled Port becomes 'true' and ends when it becomes 'false'. The counts of frames and octets can be derived from those maintained to support from Interface MIB counters for the SecY's or the PAC's Controlled Port, but differs in that the counts are zeroed when the session begins.")
_Ieee8021XPaeSessionControlledPortNumber_Type = InterfaceIndex
_Ieee8021XPaeSessionControlledPortNumber_Object = MibTableColumn
ieee8021XPaeSessionControlledPortNumber = _Ieee8021XPaeSessionControlledPortNumber_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1, 1),
    _Ieee8021XPaeSessionControlledPortNumber_Type()
)
ieee8021XPaeSessionControlledPortNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ieee8021XPaeSessionControlledPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeSessionControlledPortNumber.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaeSessionControlledPortNumber.setDescription("The index to identify the 'Controlled Port' interface's session information for a PAE.")
_Ieee8021XPaePortSessionOctetsRx_Type = Counter64
_Ieee8021XPaePortSessionOctetsRx_Object = MibTableColumn
ieee8021XPaePortSessionOctetsRx = _Ieee8021XPaePortSessionOctetsRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1, 2),
    _Ieee8021XPaePortSessionOctetsRx_Type()
)
ieee8021XPaePortSessionOctetsRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionOctetsRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionOctetsRx.setUnits("Octets")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionOctetsRx.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionOctetsRx.setDescription("The number of octets received in this session of this PAE. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ieee8021XPaePortSessionStartTime.")
_Ieee8021XPaePortSessionOctetsTx_Type = Counter64
_Ieee8021XPaePortSessionOctetsTx_Object = MibTableColumn
ieee8021XPaePortSessionOctetsTx = _Ieee8021XPaePortSessionOctetsTx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1, 3),
    _Ieee8021XPaePortSessionOctetsTx_Type()
)
ieee8021XPaePortSessionOctetsTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionOctetsTx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionOctetsTx.setUnits("Octets")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionOctetsTx.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionOctetsTx.setDescription("The number of octets transmitted in this session of this PAE. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ieee8021XPaePortSessionStartTime.")
_Ieee8021XPaePortSessionPktsRx_Type = Counter64
_Ieee8021XPaePortSessionPktsRx_Object = MibTableColumn
ieee8021XPaePortSessionPktsRx = _Ieee8021XPaePortSessionPktsRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1, 4),
    _Ieee8021XPaePortSessionPktsRx_Type()
)
ieee8021XPaePortSessionPktsRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionPktsRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionPktsRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionPktsRx.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionPktsRx.setDescription("The number of packets received in this session of this PAE. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ieee8021XPaePortSessionStartTime.")
_Ieee8021XPaePortSessionPktsTx_Type = Counter64
_Ieee8021XPaePortSessionPktsTx_Object = MibTableColumn
ieee8021XPaePortSessionPktsTx = _Ieee8021XPaePortSessionPktsTx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1, 5),
    _Ieee8021XPaePortSessionPktsTx_Type()
)
ieee8021XPaePortSessionPktsTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionPktsTx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionPktsTx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionPktsTx.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionPktsTx.setDescription("The number of packets transmitted in this session of this PAE. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ieee8021XPaePortSessionStartTime.")


class _Ieee8021XPaePortSessionId_Type(SnmpAdminString):
    """Custom type ieee8021XPaePortSessionId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(3, 253),
    )


_Ieee8021XPaePortSessionId_Type.__name__ = "SnmpAdminString"
_Ieee8021XPaePortSessionId_Object = MibTableColumn
ieee8021XPaePortSessionId = _Ieee8021XPaePortSessionId_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1, 6),
    _Ieee8021XPaePortSessionId_Type()
)
ieee8021XPaePortSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionId.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionId.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionId.setDescription("The session identifier for this session of the PAE. A UTF-8 string, uniquely identifying the session within the context of the PAE's system.")
_Ieee8021XPaePortSessionStartTime_Type = TimeStamp
_Ieee8021XPaePortSessionStartTime_Object = MibTableColumn
ieee8021XPaePortSessionStartTime = _Ieee8021XPaePortSessionStartTime_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1, 7),
    _Ieee8021XPaePortSessionStartTime_Type()
)
ieee8021XPaePortSessionStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionStartTime.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionStartTime.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionStartTime.setDescription("The starting time of this session.")
_Ieee8021XPaePortSessionIntervalTime_Type = TimeInterval
_Ieee8021XPaePortSessionIntervalTime_Object = MibTableColumn
ieee8021XPaePortSessionIntervalTime = _Ieee8021XPaePortSessionIntervalTime_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1, 8),
    _Ieee8021XPaePortSessionIntervalTime_Type()
)
ieee8021XPaePortSessionIntervalTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionIntervalTime.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionIntervalTime.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionIntervalTime.setDescription("The duration time of the session has been last.")


class _Ieee8021XPaePortSessionTerminate_Type(Integer32):
    """Custom type ieee8021XPaePortSessionTerminate based on Integer32"""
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
        *(("macOperFailed", 1),
          ("sysAccessDisableOrPortInit", 2),
          ("receiveEapolLogOff", 3),
          ("eapReauthFailure", 4),
          ("mkaFailure", 5),
          ("newSessionBegin", 6),
          ("notTerminateYet", 7))
    )


_Ieee8021XPaePortSessionTerminate_Type.__name__ = "Integer32"
_Ieee8021XPaePortSessionTerminate_Object = MibTableColumn
ieee8021XPaePortSessionTerminate = _Ieee8021XPaePortSessionTerminate_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1, 9),
    _Ieee8021XPaePortSessionTerminate_Type()
)
ieee8021XPaePortSessionTerminate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionTerminate.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionTerminate.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionTerminate.setDescription("The reason for the session termination, one of the following : 'macOperFailed' : 'Common Port' for this PAE is not operational. 'sysAccessDisableOrPortInit' : The ieee8021XPaeSysAccessControl object is set to 'false' or initialization process of this PAE is invoked. 'receiveEapolLogOff' : The PAE has received EAPOL-Logoff frame. 'eapReauthFailure' : EAP reauthentication has failed. 'mkaFailure' : MKA failure or other MKA termination. 'newSessionBegin' : New session beginning. 'notTerminateYet' : Not Terminated Yet.")


class _Ieee8021XPaePortSessionUserName_Type(SnmpAdminString):
    """Custom type ieee8021XPaePortSessionUserName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 253),
    )


_Ieee8021XPaePortSessionUserName_Type.__name__ = "SnmpAdminString"
_Ieee8021XPaePortSessionUserName_Object = MibTableColumn
ieee8021XPaePortSessionUserName = _Ieee8021XPaePortSessionUserName_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 2, 1, 10),
    _Ieee8021XPaePortSessionUserName_Type()
)
ieee8021XPaePortSessionUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionUserName.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionUserName.setReference("802.1X Clause 12.5.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XPaePortSessionUserName.setDescription("The session user name for this session in the PAE. A UTF-8 string, representing the identity of the peer Supplicant. If no such information, zero length string will return.")
_Ieee8021XLogonNIDTable_Object = MibTable
ieee8021XLogonNIDTable = _Ieee8021XLogonNIDTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 3)
)
if mibBuilder.loadTexts:
    ieee8021XLogonNIDTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDTable.setReference("802.1X Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDTable.setDescription("The Logon Process may use Network Identities (NIDs) to manage its use of authentication credentials, cached CAKs, and announcements. This table provides the NID information for Logon Process. For the writeable objects in this table, the configured value shall be stored in persistent memory and remain unchanged across a re-initialization of the management system of the entity.")
_Ieee8021XLogonNIDEntry_Object = MibTableRow
ieee8021XLogonNIDEntry = _Ieee8021XLogonNIDEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 3, 1)
)
ieee8021XLogonNIDEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
)
if mibBuilder.loadTexts:
    ieee8021XLogonNIDEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDEntry.setDescription("An entry provides the NID information for a Logon Process.")
_Ieee8021XLogonNIDConnectedNID_Type = Ieee8021XPaeNID
_Ieee8021XLogonNIDConnectedNID_Object = MibTableColumn
ieee8021XLogonNIDConnectedNID = _Ieee8021XLogonNIDConnectedNID_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 3, 1, 1),
    _Ieee8021XLogonNIDConnectedNID_Type()
)
ieee8021XLogonNIDConnectedNID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDConnectedNID.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDConnectedNID.setReference("802.1X Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDConnectedNID.setDescription("The NID associated with the current connectivity (possibly unauthenticated) provided by the operation of the CP state machine. This object can differ from both the ieee8021XLogonNIDSelectedNID and the ieee8021XLogonNIDRequestedNID objects in the same row if authenticated connectivity (either secure or unsecured) has already been established, and EAP authentication and MKA operation for both of the latter have not met the necessary conditions (as specified by the control variables unauthAllowed and unsecureAllowed).")
_Ieee8021XLogonNIDRequestedNID_Type = Ieee8021XPaeNIDOrNull
_Ieee8021XLogonNIDRequestedNID_Object = MibTableColumn
ieee8021XLogonNIDRequestedNID = _Ieee8021XLogonNIDRequestedNID_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 3, 1, 2),
    _Ieee8021XLogonNIDRequestedNID_Type()
)
ieee8021XLogonNIDRequestedNID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDRequestedNID.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDRequestedNID.setReference("802.1X Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDRequestedNID.setDescription("The NID marked as access requested in announcements, as determined from EAPOL-Start frames. The default of this object is as the configured value of object ieee8021XLogonNIDSelectedNID. This object information provides context for the PAE's EAP Authenticator. If no EAPOL-Start frame has been received since the PAE's 'Common Port' became operational, or the last EAPOL-Start frame received for the port did not contain a requested NID, the object will take on the value of the object ieee8021XLogonNIDSelectedNID in the same row.")


class _Ieee8021XLogonNIDSelectedNID_Type(Ieee8021XPaeNIDOrNull):
    """Custom type ieee8021XLogonNIDSelectedNID based on Ieee8021XPaeNIDOrNull"""
    defaultValue = OctetString("")


_Ieee8021XLogonNIDSelectedNID_Type.__name__ = "Ieee8021XPaeNIDOrNull"
_Ieee8021XLogonNIDSelectedNID_Object = MibTableColumn
ieee8021XLogonNIDSelectedNID = _Ieee8021XLogonNIDSelectedNID_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 2, 3, 1, 3),
    _Ieee8021XLogonNIDSelectedNID_Type()
)
ieee8021XLogonNIDSelectedNID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDSelectedNID.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDSelectedNID.setReference("802.1X Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XLogonNIDSelectedNID.setDescription("The NID currently configured for use by an access 'Controlled Port' when transmitting EAPOL-Start frames. The default of this object is empty string. This object may be either explicitly configured by management or determined by the PAE using NID selection algorithms. If no authentication is in progress, and the current connectivity is terminated and then starts again, ieee8021XLogonNIDConnectedNID will take on the value of ieee8021XLogonNIDRequestedNID (though a PAE NID's election algorithm, if used, can subsequently select another NID).")
_Ieee8021XPaeAuthenticator_ObjectIdentity = ObjectIdentity
ieee8021XPaeAuthenticator = _Ieee8021XPaeAuthenticator_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3)
)
_Ieee8021XAuthenticatorTable_Object = MibTable
ieee8021XAuthenticatorTable = _Ieee8021XAuthenticatorTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ieee8021XAuthenticatorTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAuthenticatorTable.setReference("802.1X Clause 8, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAuthenticatorTable.setDescription("A table that contains the configuration objects for the Authenticator PAE associated with each port. This table will be instantiated if the object ieee8021XPaePortAuthenticatorEnable in the corresponding entry of the ieee8021XPaePortTable is 'true'. For the writeable objects in this table, the configured value shall be stored in persistent memory and remain unchanged across a re-initialization of the management system of the entity.")
_Ieee8021XAuthenticatorEntry_Object = MibTableRow
ieee8021XAuthenticatorEntry = _Ieee8021XAuthenticatorEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3, 1, 1)
)
ieee8021XAuthenticatorEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
)
if mibBuilder.loadTexts:
    ieee8021XAuthenticatorEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAuthenticatorEntry.setDescription("An entry that contains the Authenticator configuration objects for the PAE.")
_Ieee8021XAuthPaeAuthenticate_Type = TruthValue
_Ieee8021XAuthPaeAuthenticate_Object = MibTableColumn
ieee8021XAuthPaeAuthenticate = _Ieee8021XAuthPaeAuthenticate_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3, 1, 1, 1),
    _Ieee8021XAuthPaeAuthenticate_Type()
)
ieee8021XAuthPaeAuthenticate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeAuthenticate.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeAuthenticate.setReference("IEEE 802.1X Clause 8, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeAuthenticate.setDescription("This object will be set 'true' by the PAE authenticator to request authentication, and if this object is 'true', reauthentication is allowed. This object will be 'false' while the PAE authenticator revokes authentication.")
_Ieee8021XAuthPaeAuthenticated_Type = TruthValue
_Ieee8021XAuthPaeAuthenticated_Object = MibTableColumn
ieee8021XAuthPaeAuthenticated = _Ieee8021XAuthPaeAuthenticated_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3, 1, 1, 2),
    _Ieee8021XAuthPaeAuthenticated_Type()
)
ieee8021XAuthPaeAuthenticated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeAuthenticated.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeAuthenticated.setReference("IEEE 802.1X Clause 8, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeAuthenticated.setDescription("This object will be set 'true' by PACP if the PAE authenticator currently authenticated, and 'false' if the authentication fails or is revoked.")
_Ieee8021XAuthPaeFailed_Type = TruthValue
_Ieee8021XAuthPaeFailed_Object = MibTableColumn
ieee8021XAuthPaeFailed = _Ieee8021XAuthPaeFailed_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3, 1, 1, 3),
    _Ieee8021XAuthPaeFailed_Type()
)
ieee8021XAuthPaeFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeFailed.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeFailed.setReference("IEEE 802.1X Clause 8, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeFailed.setDescription("This object will be set 'true' by PACP if the authentication has failed or has been terminated. The cause could be a failure returned by EAP, either immediately or following a reauthentication, an excessive number of attempts to authenticate (either immediately or upon reauthentication), or the authenticator deasserting authenticate, the object authPaeAuthenticate in the same row is 'false'. The PACP will set the object authPaeAuthenticated false as well as setting the object 'true'.")
_Ieee8021XAuthPaeReAuthEnabled_Type = TruthValue
_Ieee8021XAuthPaeReAuthEnabled_Object = MibTableColumn
ieee8021XAuthPaeReAuthEnabled = _Ieee8021XAuthPaeReAuthEnabled_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3, 1, 1, 4),
    _Ieee8021XAuthPaeReAuthEnabled_Type()
)
ieee8021XAuthPaeReAuthEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeReAuthEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeReAuthEnabled.setReference("IEEE 802.1X Clause 8.9, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeReAuthEnabled.setDescription("This object is set 'true' if PACP should initiate reauthentication periodically, 'false' otherwise . Reading this object always returns 'false'.")


class _Ieee8021XAuthPaeQuietPeriod_Type(Unsigned32):
    """Custom type ieee8021XAuthPaeQuietPeriod based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ieee8021XAuthPaeQuietPeriod_Type.__name__ = "Unsigned32"
_Ieee8021XAuthPaeQuietPeriod_Object = MibTableColumn
ieee8021XAuthPaeQuietPeriod = _Ieee8021XAuthPaeQuietPeriod_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3, 1, 1, 5),
    _Ieee8021XAuthPaeQuietPeriod_Type()
)
ieee8021XAuthPaeQuietPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeQuietPeriod.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeQuietPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeQuietPeriod.setReference("IEEE 802.1X Clause 8.6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeQuietPeriod.setDescription("This object indicates a waiting period after a failed authentication attempt, before another attempt is permitted.")


class _Ieee8021XAuthPaeReauthPeriod_Type(Unsigned32):
    """Custom type ieee8021XAuthPaeReauthPeriod based on Unsigned32"""
    defaultValue = 3600

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ieee8021XAuthPaeReauthPeriod_Type.__name__ = "Unsigned32"
_Ieee8021XAuthPaeReauthPeriod_Object = MibTableColumn
ieee8021XAuthPaeReauthPeriod = _Ieee8021XAuthPaeReauthPeriod_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3, 1, 1, 6),
    _Ieee8021XAuthPaeReauthPeriod_Type()
)
ieee8021XAuthPaeReauthPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeReauthPeriod.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeReauthPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeReauthPeriod.setReference("IEEE 802.1X Clause 8.6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeReauthPeriod.setDescription("This object indicates the time period of the reauthentication to the supplicant.")


class _Ieee8021XAuthPaeRetryMax_Type(Unsigned32):
    """Custom type ieee8021XAuthPaeRetryMax based on Unsigned32"""
    defaultValue = 2


_Ieee8021XAuthPaeRetryMax_Type.__name__ = "Unsigned32"
_Ieee8021XAuthPaeRetryMax_Object = MibTableColumn
ieee8021XAuthPaeRetryMax = _Ieee8021XAuthPaeRetryMax_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3, 1, 1, 7),
    _Ieee8021XAuthPaeRetryMax_Type()
)
ieee8021XAuthPaeRetryMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeRetryMax.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeRetryMax.setUnits("times")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeRetryMax.setReference("IEEE 802.1X Clause 8.9, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeRetryMax.setDescription("The maximum number of authentication attempts before failure is reported to the Logon Process, and the authPaeQuietPeriod timer imposed before further attempts are permitted.")
_Ieee8021XAuthPaeRetryCount_Type = Gauge32
_Ieee8021XAuthPaeRetryCount_Object = MibTableColumn
ieee8021XAuthPaeRetryCount = _Ieee8021XAuthPaeRetryCount_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 3, 1, 1, 8),
    _Ieee8021XAuthPaeRetryCount_Type()
)
ieee8021XAuthPaeRetryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeRetryCount.setUnits("times")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeRetryCount.setReference("IEEE 802.1X Clause 8.9")
if mibBuilder.loadTexts:
    ieee8021XAuthPaeRetryCount.setDescription("The count of the number of authentication attempts.")
_Ieee8021XPaeSupplicant_ObjectIdentity = ObjectIdentity
ieee8021XPaeSupplicant = _Ieee8021XPaeSupplicant_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 4)
)
_Ieee8021XSupplicantTable_Object = MibTable
ieee8021XSupplicantTable = _Ieee8021XSupplicantTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ieee8021XSupplicantTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XSupplicantTable.setReference("802.1X Clause 8, Figure 8-6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XSupplicantTable.setDescription("A table that contains the configuration objects for the Supplicant PAE associated with each port. For the writeable objects in this table, the configured value shall be stored in persistent memory and remain unchanged across a re-initialization of the management system of the entity.")
_Ieee8021XSupplicantEntry_Object = MibTableRow
ieee8021XSupplicantEntry = _Ieee8021XSupplicantEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 4, 1, 1)
)
ieee8021XSupplicantEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
)
if mibBuilder.loadTexts:
    ieee8021XSupplicantEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XSupplicantEntry.setDescription("The configuration information for an Supplicant PAE.")
_Ieee8021XSuppPaeAuthenticate_Type = TruthValue
_Ieee8021XSuppPaeAuthenticate_Object = MibTableColumn
ieee8021XSuppPaeAuthenticate = _Ieee8021XSuppPaeAuthenticate_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 4, 1, 1, 1),
    _Ieee8021XSuppPaeAuthenticate_Type()
)
ieee8021XSuppPaeAuthenticate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeAuthenticate.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeAuthenticate.setReference("IEEE 802.1X Clause 8.4, Figure 8-6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeAuthenticate.setDescription("This object will be set 'true' by the PAE supplicant to request authentication, and if this object is 'true', reauthentication is allowed. This object will be 'false' while the PAE supplicant revokes authentication.")
_Ieee8021XSuppPaeAuthenticated_Type = TruthValue
_Ieee8021XSuppPaeAuthenticated_Object = MibTableColumn
ieee8021XSuppPaeAuthenticated = _Ieee8021XSuppPaeAuthenticated_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 4, 1, 1, 2),
    _Ieee8021XSuppPaeAuthenticated_Type()
)
ieee8021XSuppPaeAuthenticated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeAuthenticated.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeAuthenticated.setReference("IEEE 802.1X Clause 8.4, Figure 8-6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeAuthenticated.setDescription("This object will be set 'true' by PACP if the PAE supplicant currently authenticated, and 'false' if the authentication fails or is revoked.")
_Ieee8021XSuppPaeFailed_Type = TruthValue
_Ieee8021XSuppPaeFailed_Object = MibTableColumn
ieee8021XSuppPaeFailed = _Ieee8021XSuppPaeFailed_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 4, 1, 1, 3),
    _Ieee8021XSuppPaeFailed_Type()
)
ieee8021XSuppPaeFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeFailed.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeFailed.setReference("IEEE 802.1X Clause 8.4, Figure 8-6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeFailed.setDescription("This object will be set 'true' by PACP if the authentication has failed or has been terminated. The cause could be a failure returned by EAP, either immediately or following a reauthentication, an excessive number of attempts to authenticate (either immediately or upon reauthentication), or the supplicant deasserting authenticate, the object ieee8021XSuppPaeAuthenticate in the same row is 'false'. The PACP will set the object ieee8021XSuppPaeAuthenticated false as well as setting the object 'true'.")


class _Ieee8021XSuppPaeHelloPeriod_Type(Unsigned32):
    """Custom type ieee8021XSuppPaeHelloPeriod based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ieee8021XSuppPaeHelloPeriod_Type.__name__ = "Unsigned32"
_Ieee8021XSuppPaeHelloPeriod_Object = MibTableColumn
ieee8021XSuppPaeHelloPeriod = _Ieee8021XSuppPaeHelloPeriod_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 4, 1, 1, 4),
    _Ieee8021XSuppPaeHelloPeriod_Type()
)
ieee8021XSuppPaeHelloPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeHelloPeriod.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeHelloPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeHelloPeriod.setReference("IEEE 802.1X Clause 8.6, Figure 8-6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeHelloPeriod.setDescription("This object indicated a waiting time period after a failed authentication attempt, before another attempt is permitted.")


class _Ieee8021XSuppPaeRetryMax_Type(Unsigned32):
    """Custom type ieee8021XSuppPaeRetryMax based on Unsigned32"""
    defaultValue = 2


_Ieee8021XSuppPaeRetryMax_Type.__name__ = "Unsigned32"
_Ieee8021XSuppPaeRetryMax_Object = MibTableColumn
ieee8021XSuppPaeRetryMax = _Ieee8021XSuppPaeRetryMax_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 4, 1, 1, 5),
    _Ieee8021XSuppPaeRetryMax_Type()
)
ieee8021XSuppPaeRetryMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeRetryMax.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeRetryMax.setUnits("times")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeRetryMax.setReference("IEEE 802.1X Clause 8.7, Figure 8-6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeRetryMax.setDescription("The maximum number of authentication attempts before failure is reported to the Logon Process, and the ieee8021XSuppPaeHelloPeriod timer imposed before further attempts are permitted.")
_Ieee8021XSuppPaeRetryCount_Type = Gauge32
_Ieee8021XSuppPaeRetryCount_Object = MibTableColumn
ieee8021XSuppPaeRetryCount = _Ieee8021XSuppPaeRetryCount_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 4, 1, 1, 6),
    _Ieee8021XSuppPaeRetryCount_Type()
)
ieee8021XSuppPaeRetryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeRetryCount.setUnits("times")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeRetryCount.setReference("IEEE 802.1X Clause 8.7, Figure 8-6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XSuppPaeRetryCount.setDescription("The count of the number of authentication attempts.")
_Ieee8021XPaeEapol_ObjectIdentity = ObjectIdentity
ieee8021XPaeEapol = _Ieee8021XPaeEapol_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5)
)
_Ieee8021XEapolStatsTable_Object = MibTable
ieee8021XEapolStatsTable = _Ieee8021XEapolStatsTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ieee8021XEapolStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolStatsTable.setReference("802.1X Clause 12.8, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolStatsTable.setDescription("A table in system level contains the EAPOL statistics and diagnostics information supported by PAE.")
_Ieee8021XEapolStatsEntry_Object = MibTableRow
ieee8021XEapolStatsEntry = _Ieee8021XEapolStatsEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1)
)
ieee8021XEapolStatsEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
)
if mibBuilder.loadTexts:
    ieee8021XEapolStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolStatsEntry.setDescription("An entry contains the EAPOL statistics and diagnostics information for a PAE.")
_Ieee8021XEapolInvalidFramesRx_Type = Counter32
_Ieee8021XEapolInvalidFramesRx_Object = MibTableColumn
ieee8021XEapolInvalidFramesRx = _Ieee8021XEapolInvalidFramesRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 1),
    _Ieee8021XEapolInvalidFramesRx_Type()
)
ieee8021XEapolInvalidFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolInvalidFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolInvalidFramesRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolInvalidFramesRx.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolInvalidFramesRx.setDescription("The number of invalid EAPOL frames of any type that have been received by this PAE.")
_Ieee8021XEapolEapLengthErrorFramesRx_Type = Counter32
_Ieee8021XEapolEapLengthErrorFramesRx_Object = MibTableColumn
ieee8021XEapolEapLengthErrorFramesRx = _Ieee8021XEapolEapLengthErrorFramesRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 2),
    _Ieee8021XEapolEapLengthErrorFramesRx_Type()
)
ieee8021XEapolEapLengthErrorFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolEapLengthErrorFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolEapLengthErrorFramesRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolEapLengthErrorFramesRx.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolEapLengthErrorFramesRx.setDescription("The number of EAPOL frames that the Packet Body Length does not match a Packet Body that is contained within the octets of the received EAPOL MPDU in this PAE.")
_Ieee8021XEapolAnnouncementFramesRx_Type = Counter32
_Ieee8021XEapolAnnouncementFramesRx_Object = MibTableColumn
ieee8021XEapolAnnouncementFramesRx = _Ieee8021XEapolAnnouncementFramesRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 3),
    _Ieee8021XEapolAnnouncementFramesRx_Type()
)
ieee8021XEapolAnnouncementFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementFramesRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementFramesRx.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementFramesRx.setDescription("The number of EAPOL-Announcement frames that have been received by this PAE.")
_Ieee8021XEapolAnnouncementReqFramesRx_Type = Counter32
_Ieee8021XEapolAnnouncementReqFramesRx_Object = MibTableColumn
ieee8021XEapolAnnouncementReqFramesRx = _Ieee8021XEapolAnnouncementReqFramesRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 4),
    _Ieee8021XEapolAnnouncementReqFramesRx_Type()
)
ieee8021XEapolAnnouncementReqFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementReqFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementReqFramesRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementReqFramesRx.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementReqFramesRx.setDescription("The number of EAPOL-Announcement-Req frames that have been received by this PAE.")
_Ieee8021XEapolPortUnavailableFramesRx_Type = Counter32
_Ieee8021XEapolPortUnavailableFramesRx_Object = MibTableColumn
ieee8021XEapolPortUnavailableFramesRx = _Ieee8021XEapolPortUnavailableFramesRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 5),
    _Ieee8021XEapolPortUnavailableFramesRx_Type()
)
ieee8021XEapolPortUnavailableFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolPortUnavailableFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolPortUnavailableFramesRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolPortUnavailableFramesRx.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolPortUnavailableFramesRx.setDescription("The number of EAPOL frames that are discarded because their processing would require the creation of a virtual port, for which there are inadequate or constrained resources, or an existing virtual port and no such port currently exists. If virtual port is not supported, this object should be always 0.")
_Ieee8021XEapolStartFramesRx_Type = Counter32
_Ieee8021XEapolStartFramesRx_Object = MibTableColumn
ieee8021XEapolStartFramesRx = _Ieee8021XEapolStartFramesRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 6),
    _Ieee8021XEapolStartFramesRx_Type()
)
ieee8021XEapolStartFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolStartFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolStartFramesRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolStartFramesRx.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolStartFramesRx.setDescription("The number of EAPOL-Start frames that have been received by this PAE.")
_Ieee8021XEapolEapFramesRx_Type = Counter32
_Ieee8021XEapolEapFramesRx_Object = MibTableColumn
ieee8021XEapolEapFramesRx = _Ieee8021XEapolEapFramesRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 7),
    _Ieee8021XEapolEapFramesRx_Type()
)
ieee8021XEapolEapFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolEapFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolEapFramesRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolEapFramesRx.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolEapFramesRx.setDescription("The number of EAPOL-EAP frames that have been received by this PAE.")
_Ieee8021XEapolLogoffFramesRx_Type = Counter32
_Ieee8021XEapolLogoffFramesRx_Object = MibTableColumn
ieee8021XEapolLogoffFramesRx = _Ieee8021XEapolLogoffFramesRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 8),
    _Ieee8021XEapolLogoffFramesRx_Type()
)
ieee8021XEapolLogoffFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolLogoffFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolLogoffFramesRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolLogoffFramesRx.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolLogoffFramesRx.setDescription("The number of EAPOL-Logoff frames that have been received by this PAE.")
_Ieee8021XEapolMkNoCknFramesRx_Type = Counter32
_Ieee8021XEapolMkNoCknFramesRx_Object = MibTableColumn
ieee8021XEapolMkNoCknFramesRx = _Ieee8021XEapolMkNoCknFramesRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 9),
    _Ieee8021XEapolMkNoCknFramesRx_Type()
)
ieee8021XEapolMkNoCknFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolMkNoCknFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolMkNoCknFramesRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolMkNoCknFramesRx.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolMkNoCknFramesRx.setDescription("The number of MKPDUs received with MKA not enabled or CKN not recognized in this PAE.")
_Ieee8021XEapolMkInvalidFramesRx_Type = Counter32
_Ieee8021XEapolMkInvalidFramesRx_Object = MibTableColumn
ieee8021XEapolMkInvalidFramesRx = _Ieee8021XEapolMkInvalidFramesRx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 10),
    _Ieee8021XEapolMkInvalidFramesRx_Type()
)
ieee8021XEapolMkInvalidFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolMkInvalidFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolMkInvalidFramesRx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolMkInvalidFramesRx.setReference("802.1X Clause 12.8.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolMkInvalidFramesRx.setDescription("The number of MKPDUs failing in message authentication on receipt process in this PAE.")
_Ieee8021XEapolLastRxFrameVersion_Type = Unsigned32
_Ieee8021XEapolLastRxFrameVersion_Object = MibTableColumn
ieee8021XEapolLastRxFrameVersion = _Ieee8021XEapolLastRxFrameVersion_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 11),
    _Ieee8021XEapolLastRxFrameVersion_Type()
)
ieee8021XEapolLastRxFrameVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolLastRxFrameVersion.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolLastRxFrameVersion.setReference("802.1X Clause 12.8.2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolLastRxFrameVersion.setDescription("The version of last received EAPOL frame by this PAE.")
_Ieee8021XEapolLastRxFrameSource_Type = MacAddress
_Ieee8021XEapolLastRxFrameSource_Object = MibTableColumn
ieee8021XEapolLastRxFrameSource = _Ieee8021XEapolLastRxFrameSource_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 12),
    _Ieee8021XEapolLastRxFrameSource_Type()
)
ieee8021XEapolLastRxFrameSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolLastRxFrameSource.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolLastRxFrameSource.setReference("802.1X Clause 12.8.2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolLastRxFrameSource.setDescription("The source MAC address of last received EAPOL frame by this PAE.")
_Ieee8021XEapolSuppEapFramesTx_Type = Counter32
_Ieee8021XEapolSuppEapFramesTx_Object = MibTableColumn
ieee8021XEapolSuppEapFramesTx = _Ieee8021XEapolSuppEapFramesTx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 13),
    _Ieee8021XEapolSuppEapFramesTx_Type()
)
ieee8021XEapolSuppEapFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolSuppEapFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolSuppEapFramesTx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolSuppEapFramesTx.setReference("802.1X Clause 12.8.3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolSuppEapFramesTx.setDescription("The number of EAPOL-EAP frames that have been transmitted by the supplicant of this PAE.")
_Ieee8021XEapolLogoffFramesTx_Type = Counter32
_Ieee8021XEapolLogoffFramesTx_Object = MibTableColumn
ieee8021XEapolLogoffFramesTx = _Ieee8021XEapolLogoffFramesTx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 14),
    _Ieee8021XEapolLogoffFramesTx_Type()
)
ieee8021XEapolLogoffFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolLogoffFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolLogoffFramesTx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolLogoffFramesTx.setReference("802.1X Clause 12.8.3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolLogoffFramesTx.setDescription("The number of EAPOL-Logoff frames that have been transmitted by this PAE.")
_Ieee8021XEapolAnnouncementFramesTx_Type = Counter32
_Ieee8021XEapolAnnouncementFramesTx_Object = MibTableColumn
ieee8021XEapolAnnouncementFramesTx = _Ieee8021XEapolAnnouncementFramesTx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 15),
    _Ieee8021XEapolAnnouncementFramesTx_Type()
)
ieee8021XEapolAnnouncementFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementFramesTx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementFramesTx.setReference("802.1X Clause 12.8.3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementFramesTx.setDescription("The number of EAPOL-Announcement frames that have been transmitted by this PAE.")
_Ieee8021XEapolAnnouncementReqFramesTx_Type = Counter32
_Ieee8021XEapolAnnouncementReqFramesTx_Object = MibTableColumn
ieee8021XEapolAnnouncementReqFramesTx = _Ieee8021XEapolAnnouncementReqFramesTx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 16),
    _Ieee8021XEapolAnnouncementReqFramesTx_Type()
)
ieee8021XEapolAnnouncementReqFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementReqFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementReqFramesTx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementReqFramesTx.setReference("802.1X Clause 12.8.3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolAnnouncementReqFramesTx.setDescription("The number of EAPOL-Announcement-Req frames that have been transmitted by this PAE.")
_Ieee8021XEapolStartFramesTx_Type = Counter32
_Ieee8021XEapolStartFramesTx_Object = MibTableColumn
ieee8021XEapolStartFramesTx = _Ieee8021XEapolStartFramesTx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 17),
    _Ieee8021XEapolStartFramesTx_Type()
)
ieee8021XEapolStartFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolStartFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolStartFramesTx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolStartFramesTx.setReference("802.1X Clause 12.8.3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolStartFramesTx.setDescription("The number of EAPOL-Start frames that have been received by this PAE.")
_Ieee8021XEapolAuthEapFramesTx_Type = Counter32
_Ieee8021XEapolAuthEapFramesTx_Object = MibTableColumn
ieee8021XEapolAuthEapFramesTx = _Ieee8021XEapolAuthEapFramesTx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 18),
    _Ieee8021XEapolAuthEapFramesTx_Type()
)
ieee8021XEapolAuthEapFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolAuthEapFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolAuthEapFramesTx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolAuthEapFramesTx.setReference("802.1X Clause 12.8.3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolAuthEapFramesTx.setDescription("The number of EAPOL-EAP frames that have been transmitted by the authenticator of this PAE.")
_Ieee8021XEapolMkaFramesTx_Type = Counter32
_Ieee8021XEapolMkaFramesTx_Object = MibTableColumn
ieee8021XEapolMkaFramesTx = _Ieee8021XEapolMkaFramesTx_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 5, 1, 1, 19),
    _Ieee8021XEapolMkaFramesTx_Type()
)
ieee8021XEapolMkaFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XEapolMkaFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XEapolMkaFramesTx.setUnits("Packets")
if mibBuilder.loadTexts:
    ieee8021XEapolMkaFramesTx.setReference("802.1X Clause 12.8.3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XEapolMkaFramesTx.setDescription("The number of EAPOL-MKA frames with no CKN information that have been transmitted by this PAE.")
_Ieee8021XPaeKaY_ObjectIdentity = ObjectIdentity
ieee8021XPaeKaY = _Ieee8021XPaeKaY_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6)
)
_Ieee8021XKayMkaTable_Object = MibTable
ieee8021XKayMkaTable = _Ieee8021XKayMkaTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1)
)
if mibBuilder.loadTexts:
    ieee8021XKayMkaTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaTable.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaTable.setDescription("A table of system level information for each interface supported by the KaY (Key Agreement Entity). This table will be instantiated if the object ieee8021XPaePortKayMkaEnable in the corresponding entry of the ieee8021XPaePortTable is 'true'. The following terms are used to identify roles within the MKA protocol or protocol scenarios and the MIB description : participant : An instance of MKA, transmitting and receiving frames protected by keys derived from a single CAK, and operating with positive intent, obeying the protocol. member: A participant that possesses the CAK that can be used to prove liveness and to obtain membership in the CA under discussion. actor: The participant under discussion, usually in the KaY being described. partners: Participants or members attached to the same LAN as the actor, excluding the actor. principal actor: The actor participating in the MKA instance that has elected the highest priority key server. Each participant selects the live participant advertising the highest priority as its key server provided that participant has not selected another as its key server or is unwilling to act as the key server. If a key server cannot be selected SAKs are not distributed. In the event of a tie for highest priority key server, the member with the highest priority SCI is chosen. For consistency with other uses of the SCI's MAC Address component as a priority, numerically lower values of the key server priority and SCI are accorded the highest priority. For the writeable objects in this table, the configured value shall be stored in persistent memory and remain unchanged across a re-initialization of the management system of the entity.")
_Ieee8021XKayMkaEntry_Object = MibTableRow
ieee8021XKayMkaEntry = _Ieee8021XKayMkaEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1)
)
ieee8021XKayMkaEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
)
if mibBuilder.loadTexts:
    ieee8021XKayMkaEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaEntry.setDescription("An entry containing KaY MKA management information applicable to a particular interface.")
_Ieee8021XKayMkaActive_Type = TruthValue
_Ieee8021XKayMkaActive_Object = MibTableColumn
ieee8021XKayMkaActive = _Ieee8021XKayMkaActive_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 1),
    _Ieee8021XKayMkaActive_Type()
)
ieee8021XKayMkaActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaActive.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaActive.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaActive.setDescription("This object will be 'true' if there is at least one MKA active actor, transmitting MKPDUs")
_Ieee8021XKayMkaAuthenticated_Type = TruthValue
_Ieee8021XKayMkaAuthenticated_Object = MibTableColumn
ieee8021XKayMkaAuthenticated = _Ieee8021XKayMkaAuthenticated_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 2),
    _Ieee8021XKayMkaAuthenticated_Type()
)
ieee8021XKayMkaAuthenticated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaAuthenticated.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaAuthenticated.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaAuthenticated.setDescription("This object will be 'true' if the principal actor, i.e. the participant that has the highest priority key server and one or more live peers, has determined that Controlled Port communication should proceed without MACsec.")
_Ieee8021XKayMkaSecured_Type = TruthValue
_Ieee8021XKayMkaSecured_Object = MibTableColumn
ieee8021XKayMkaSecured = _Ieee8021XKayMkaSecured_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 3),
    _Ieee8021XKayMkaSecured_Type()
)
ieee8021XKayMkaSecured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaSecured.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaSecured.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaSecured.setDescription("This object will be 'true' if the principal actor has determined that communication should use MACsec.")
_Ieee8021XKayMkaFailed_Type = TruthValue
_Ieee8021XKayMkaFailed_Object = MibTableColumn
ieee8021XKayMkaFailed = _Ieee8021XKayMkaFailed_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 4),
    _Ieee8021XKayMkaFailed_Type()
)
ieee8021XKayMkaFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaFailed.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaFailed.setReference("IEEE 802.1X Clause 9.16, Table 9-3, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaFailed.setDescription("This object will be 'true' if the object ieee8021XKayMkaSecured in the same row is 'false' and MKA Life Time has elapsed since an MKA participant was last created.")
_Ieee8021XKayMkaActorSCI_Type = SecySCI
_Ieee8021XKayMkaActorSCI_Object = MibTableColumn
ieee8021XKayMkaActorSCI = _Ieee8021XKayMkaActorSCI_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 5),
    _Ieee8021XKayMkaActorSCI_Type()
)
ieee8021XKayMkaActorSCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaActorSCI.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaActorSCI.setReference("IEEE 802.1X Clause 9.16, Figure 12-3 IEEE 802.1AE Clause 7.1.2, 10.7.1")
if mibBuilder.loadTexts:
    ieee8021XKayMkaActorSCI.setDescription("The SCI assigned by the system to the port, applies to all the port's MKA actors.")
_Ieee8021XKayMkaActorsPriority_Type = Ieee8021XMkaKeyServerPriority
_Ieee8021XKayMkaActorsPriority_Object = MibTableColumn
ieee8021XKayMkaActorsPriority = _Ieee8021XKayMkaActorsPriority_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 6),
    _Ieee8021XKayMkaActorsPriority_Type()
)
ieee8021XKayMkaActorsPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XKayMkaActorsPriority.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaActorsPriority.setReference("IEEE 802.1X Clause 9.16, Table 9-2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaActorsPriority.setDescription("The Key Server priority for all the port's MKA actors. Each participant encodes a key server priority, an 8-bit integer, in each MKPDU.")
_Ieee8021XKayMkaKeyServerPriority_Type = Ieee8021XMkaKeyServerPriority
_Ieee8021XKayMkaKeyServerPriority_Object = MibTableColumn
ieee8021XKayMkaKeyServerPriority = _Ieee8021XKayMkaKeyServerPriority_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 7),
    _Ieee8021XKayMkaKeyServerPriority_Type()
)
ieee8021XKayMkaKeyServerPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaKeyServerPriority.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaKeyServerPriority.setReference("IEEE 802.1X Clause 9.16, Table 9-2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaKeyServerPriority.setDescription("The priority of the elected Key Server through MKA in the CA.")
_Ieee8021XKayMkaKeyServerSCI_Type = SecySCI
_Ieee8021XKayMkaKeyServerSCI_Object = MibTableColumn
ieee8021XKayMkaKeyServerSCI = _Ieee8021XKayMkaKeyServerSCI_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 8),
    _Ieee8021XKayMkaKeyServerSCI_Type()
)
ieee8021XKayMkaKeyServerSCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaKeyServerSCI.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaKeyServerSCI.setReference("IEEE 802.1X Clause 9.16, Figure 12-3 IEEE 802.1AE Clause 7.1.2, 10.7.1")
if mibBuilder.loadTexts:
    ieee8021XKayMkaKeyServerSCI.setDescription("The SCI for key server for the MKA principal actor. The length of this object is 0 if there is no principal actor, or that actor has no live peers. This object matches the ieee8021XKayMkaActorSCI object in the same row if the actor is the key server.")
_Ieee8021XKayAllowedJoinGroup_Type = TruthValue
_Ieee8021XKayAllowedJoinGroup_Object = MibTableColumn
ieee8021XKayAllowedJoinGroup = _Ieee8021XKayAllowedJoinGroup_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 9),
    _Ieee8021XKayAllowedJoinGroup_Type()
)
ieee8021XKayAllowedJoinGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayAllowedJoinGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayAllowedJoinGroup.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayAllowedJoinGroup.setDescription("This object will be 'true' if the KaY will accept Group CAKs distributed by MKA protocol.")
_Ieee8021XKayAllowedFormGroup_Type = TruthValue
_Ieee8021XKayAllowedFormGroup_Object = MibTableColumn
ieee8021XKayAllowedFormGroup = _Ieee8021XKayAllowedFormGroup_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 10),
    _Ieee8021XKayAllowedFormGroup_Type()
)
ieee8021XKayAllowedFormGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayAllowedFormGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayAllowedFormGroup.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayAllowedFormGroup.setDescription("This object will be 'true' if the KaY will attempt to use point-to-point CAs to distribute a group CAK, if its MKA principal actor is the key server for all the point-to-point CAs.")
_Ieee8021XKayCreateNewGroup_Type = TruthValue
_Ieee8021XKayCreateNewGroup_Object = MibTableColumn
ieee8021XKayCreateNewGroup = _Ieee8021XKayCreateNewGroup_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 11),
    _Ieee8021XKayCreateNewGroup_Type()
)
ieee8021XKayCreateNewGroup.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XKayCreateNewGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayCreateNewGroup.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayCreateNewGroup.setDescription("This object is set 'true' if a new group CAK is to be distributed and the MKA principal actor is the key server for all point-to-point CAs. This object will be set 'false' by the KaY when distribution is complete.")


class _Ieee8021XKayMacSecCapability_Type(Integer32):
    """Custom type ieee8021XKayMacSecCapability based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noMACsec", 0),
          ("macSecCapability1", 1),
          ("macSecCapability2", 2),
          ("macSecCapability3", 3))
    )


_Ieee8021XKayMacSecCapability_Type.__name__ = "Integer32"
_Ieee8021XKayMacSecCapability_Object = MibTableColumn
ieee8021XKayMacSecCapability = _Ieee8021XKayMacSecCapability_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 12),
    _Ieee8021XKayMacSecCapability_Type()
)
ieee8021XKayMacSecCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecCapability.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecCapability.setReference("IEEE 802.1X Clause 9.6.1, Clause 9.16, Figure 12-3, Table 11-6")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecCapability.setDescription("This object indicates whether MACsec is implemented, and if so whether the implementation provides integrity protection only, integrity and integrity with confidentiality, or integrity and integrity with confidentiality with a selectable confidentiality offset of 0, 30, or 50 octets (see IEEE Std 802.1AE). 'noMACsec' : the MACsec is not implemented. 'macSecCapability1' : capable in 'integrity protection without confidentiality'. 'macSecCapability2' : capable in 'integrity protection without confidentiality' and integrity protection and confidentiali with a confidentiality offset 0',. 'macSecCapability3' : capable in 'integrity protection without confidentiality' and integrity protection and confidentiali with a confidentiality offset 0, 30 or 50'.")
_Ieee8021XKayMacSecDesired_Type = TruthValue
_Ieee8021XKayMacSecDesired_Object = MibTableColumn
ieee8021XKayMacSecDesired = _Ieee8021XKayMacSecDesired_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 13),
    _Ieee8021XKayMacSecDesired_Type()
)
ieee8021XKayMacSecDesired.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecDesired.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecDesired.setReference("IEEE 802.1X Clause 9.6.1, Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecDesired.setDescription("This object will be set 'true' if the MKA participants desire the use of MACsec to protect frames with this KaY.")
_Ieee8021XKayMacSecProtect_Type = TruthValue
_Ieee8021XKayMacSecProtect_Object = MibTableColumn
ieee8021XKayMacSecProtect = _Ieee8021XKayMacSecProtect_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 14),
    _Ieee8021XKayMacSecProtect_Type()
)
ieee8021XKayMacSecProtect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecProtect.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecProtect.setReference("IEEE 802.1X Clause 9.6.1, Clause 9.16, Figure 12-2, Figure 12-3, IEEE 802.1AE IEEE8021-SECY-MIB")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecProtect.setDescription("The status of the MACsec protection function for this KaY. 'true' : then the status of the MACsec protection function will be as object secyIfProtectFramesEnable object configured in the IEEE8021-SECY-MIB. 'false' : then the MACsec protection function is disabled by this KaY.")
_Ieee8021XKayMacSecReplayProtect_Type = TruthValue
_Ieee8021XKayMacSecReplayProtect_Object = MibTableColumn
ieee8021XKayMacSecReplayProtect = _Ieee8021XKayMacSecReplayProtect_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 15),
    _Ieee8021XKayMacSecReplayProtect_Type()
)
ieee8021XKayMacSecReplayProtect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecReplayProtect.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecReplayProtect.setReference("IEEE 802.1X Clause 9.6.1, Clause 9.16, Figure 12-2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecReplayProtect.setDescription("The status of the MACsec replay protection function for this KaY. 'true' : then the status of the MACsec replay protection function will be as secyIfReplayProtectEnable object configured in the IEEE8021-SECY-MIB. 'false' : then the MACsec replay protection function is disabled by this KaY.")
_Ieee8021XKayMacSecValidate_Type = TruthValue
_Ieee8021XKayMacSecValidate_Object = MibTableColumn
ieee8021XKayMacSecValidate = _Ieee8021XKayMacSecValidate_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 16),
    _Ieee8021XKayMacSecValidate_Type()
)
ieee8021XKayMacSecValidate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecValidate.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecValidate.setReference("IEEE 802.1X Clause 9.6.1, Clause 9.16, Figure 12-2, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecValidate.setDescription("The status of the MACsec validation function for this KaY. 'true' : then the status of the MACsec validation function will be as secyIfValidateFrames object configured in the IEEE8021-SECY-MIB. 'false' : then the MACsec validation function is enabled but only for checking without filtering out invalid frames by the SecY.")


class _Ieee8021XKayMacSecConfidentialityOffset_Type(Integer32):
    """Custom type ieee8021XKayMacSecConfidentialityOffset based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(30, 30),
        ValueRangeConstraint(50, 50),
    )


_Ieee8021XKayMacSecConfidentialityOffset_Type.__name__ = "Integer32"
_Ieee8021XKayMacSecConfidentialityOffset_Object = MibTableColumn
ieee8021XKayMacSecConfidentialityOffset = _Ieee8021XKayMacSecConfidentialityOffset_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 17),
    _Ieee8021XKayMacSecConfidentialityOffset_Type()
)
ieee8021XKayMacSecConfidentialityOffset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecConfidentialityOffset.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecConfidentialityOffset.setUnits("bytes")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecConfidentialityOffset.setReference("IEEE 802.1X Clause 9.7.1, Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMacSecConfidentialityOffset.setDescription("The confidentiality protection offset options for the selected cipher suite in the MACsec. If the cipher suite does not have this capability, the configured value of the object will not apply to the cipher suite.")
_Ieee8021XKayMkaTxKN_Type = Ieee8021XMkaKN
_Ieee8021XKayMkaTxKN_Object = MibTableColumn
ieee8021XKayMkaTxKN = _Ieee8021XKayMkaTxKN_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 18),
    _Ieee8021XKayMkaTxKN_Type()
)
ieee8021XKayMkaTxKN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaTxKN.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaTxKN.setReference("IEEE 802.1X Clause 9.8, Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaTxKN.setDescription("The key number assigned by the key server to the SAK currently being used for transmission. This object will be 0 if MACsec is not being used or the key number is not available yet.")
_Ieee8021XKayMkaTxAN_Type = RowPointer
_Ieee8021XKayMkaTxAN_Object = MibTableColumn
ieee8021XKayMkaTxAN = _Ieee8021XKayMkaTxAN_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 19),
    _Ieee8021XKayMkaTxAN_Type()
)
ieee8021XKayMkaTxAN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaTxAN.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaTxAN.setReference("IEEE 802.1X Clause 9.9, Clause 9.16, Figure 12-3, IEEE8021-SECY-MIB")
if mibBuilder.loadTexts:
    ieee8021XKayMkaTxAN.setDescription("The AN assigned by the key server for use with the key number for transmission. This row pointer will point to an entry in the secyTxSATable which the secyTxSCEncodingSA object also points to in the IEEE8021-SECY-MIB. If MACsec is not in use or the AN is not identified yet, the value of this object shall be set to the OBJECT IDENTIFIER { 0 0 }.")
_Ieee8021XKayMkaRxKN_Type = Ieee8021XMkaKN
_Ieee8021XKayMkaRxKN_Object = MibTableColumn
ieee8021XKayMkaRxKN = _Ieee8021XKayMkaRxKN_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 20),
    _Ieee8021XKayMkaRxKN_Type()
)
ieee8021XKayMkaRxKN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaRxKN.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaRxKN.setReference("IEEE 802.1X Clause 9.8, Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaRxKN.setDescription("The key number assigned by the key server to the oldest SAK currently being used for reception. It is the same as the key number for transmission if a single SAK is currently in use. This object will be 0 if MACsec is not being used or the key number is not available yet.")
_Ieee8021XKayMkaRxAN_Type = RowPointer
_Ieee8021XKayMkaRxAN_Object = MibTableColumn
ieee8021XKayMkaRxAN = _Ieee8021XKayMkaRxAN_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 1, 1, 21),
    _Ieee8021XKayMkaRxAN_Type()
)
ieee8021XKayMkaRxAN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaRxAN.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaRxAN.setReference("IEEE 802.1X Clause 9.6.1, Clause 9.16, Figure 12-3, IEEE8021-SECY-MIB")
if mibBuilder.loadTexts:
    ieee8021XKayMkaRxAN.setDescription("The AN assigned by the key server for use with the key number for reception. It is the same as AN for transmission if a single SAK is currently in use. This row pointer will point to an entry in the secyRxSATable which the secyRxSCCurrentSA object also points to in the IEEE8021-SECY-MIB. If MACsec is not in use or the AN is not identified yet, the value of this object shall be set to the OBJECT IDENTIFIER { 0 0 }.")
_Ieee8021XKayMkaParticipantTable_Object = MibTable
ieee8021XKayMkaParticipantTable = _Ieee8021XKayMkaParticipantTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2)
)
if mibBuilder.loadTexts:
    ieee8021XKayMkaParticipantTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaParticipantTable.setReference("IEEE 802.1X Clause 9.14, Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaParticipantTable.setDescription("A table for each MKA participant supported by the KaY MKA entity. For the writeable objects in this table, the configured value shall be stored in persistent memory and remain unchanged across a re-initialization of the management system of the entity.")
_Ieee8021XKayMkaParticipantEntry_Object = MibTableRow
ieee8021XKayMkaParticipantEntry = _Ieee8021XKayMkaParticipantEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1)
)
ieee8021XKayMkaParticipantEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
    (0, "IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartCKN"),
)
if mibBuilder.loadTexts:
    ieee8021XKayMkaParticipantEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaParticipantEntry.setDescription("An entry containing KaY MKA management information applicable to a MKA participant.")
_Ieee8021XKayMkaPartCKN_Type = Ieee8021XPaeCKN
_Ieee8021XKayMkaPartCKN_Object = MibTableColumn
ieee8021XKayMkaPartCKN = _Ieee8021XKayMkaPartCKN_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1, 1),
    _Ieee8021XKayMkaPartCKN_Type()
)
ieee8021XKayMkaPartCKN.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartCKN.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartCKN.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartCKN.setDescription("The CKN information for this MKA participant.")
_Ieee8021XKayMkaPartKMD_Type = Ieee8021XPaeKMD
_Ieee8021XKayMkaPartKMD_Object = MibTableColumn
ieee8021XKayMkaPartKMD = _Ieee8021XKayMkaPartKMD_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1, 2),
    _Ieee8021XKayMkaPartKMD_Type()
)
ieee8021XKayMkaPartKMD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartKMD.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartKMD.setReference("IEEE 802.1X Clause 9.16, Clause 12.6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartKMD.setDescription("The KMD information for this MKA participant.")
_Ieee8021XKayMkaPartNID_Type = Ieee8021XPaeNID
_Ieee8021XKayMkaPartNID_Object = MibTableColumn
ieee8021XKayMkaPartNID = _Ieee8021XKayMkaPartNID_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1, 3),
    _Ieee8021XKayMkaPartNID_Type()
)
ieee8021XKayMkaPartNID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartNID.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartNID.setReference("IEEE 802.1X Clause 9.16, Clause 12.6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartNID.setDescription("The NID information for this MKA participant.")
_Ieee8021XKayMkaPartCached_Type = TruthValue
_Ieee8021XKayMkaPartCached_Object = MibTableColumn
ieee8021XKayMkaPartCached = _Ieee8021XKayMkaPartCached_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1, 4),
    _Ieee8021XKayMkaPartCached_Type()
)
ieee8021XKayMkaPartCached.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartCached.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartCached.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartCached.setDescription("This object is set 'true' by the KaY if the participant's parameters are cached. If this object is 'true', this object can be set 'false' cleared by management to remove the participant's parameters from the cache.")


class _Ieee8021XKayMkaPartActive_Type(TruthValue):
    """Custom type ieee8021XKayMkaPartActive based on TruthValue"""
    defaultValue = 2


_Ieee8021XKayMkaPartActive_Type.__name__ = "TruthValue"
_Ieee8021XKayMkaPartActive_Object = MibTableColumn
ieee8021XKayMkaPartActive = _Ieee8021XKayMkaPartActive_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1, 5),
    _Ieee8021XKayMkaPartActive_Type()
)
ieee8021XKayMkaPartActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartActive.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartActive.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartActive.setDescription("This object is set 'true' if the participant is active, i.e. is currently transmitting periodic MKPDUs.")
_Ieee8021XKayMkaPartRetain_Type = TruthValue
_Ieee8021XKayMkaPartRetain_Object = MibTableColumn
ieee8021XKayMkaPartRetain = _Ieee8021XKayMkaPartRetain_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1, 6),
    _Ieee8021XKayMkaPartRetain_Type()
)
ieee8021XKayMkaPartRetain.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartRetain.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartRetain.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartRetain.setDescription("This object is set 'true' to retain the participant in the cache, even if the KaY would normally remove it (due to lack of use for example)")


class _Ieee8021XKayMkaPartActivateControl_Type(Integer32):
    """Custom type ieee8021XKayMkaPartActivateControl based on Integer32"""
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
        *(("default", 1),
          ("disabled", 2),
          ("onOperUp", 3),
          ("always", 4))
    )


_Ieee8021XKayMkaPartActivateControl_Type.__name__ = "Integer32"
_Ieee8021XKayMkaPartActivateControl_Object = MibTableColumn
ieee8021XKayMkaPartActivateControl = _Ieee8021XKayMkaPartActivateControl_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1, 7),
    _Ieee8021XKayMkaPartActivateControl_Type()
)
ieee8021XKayMkaPartActivateControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartActivateControl.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartActivateControl.setReference("IEEE 802.1X Clause 9.14, Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartActivateControl.setDescription("This object is for controlling the participant's behavior when the participant is activated. 'default' : the participant is from cached entries created by the KaY as part of normal operation, without explicit management, and is activated according to the implementation dependent policies of the KaY. 'disabled' : the participant allows the cache information to be retained, but disabled for indefinite period. 'onOperUp' : causing the participant to be activated when the PAE's part is activated, and therefore when the SecY or PAC's 'Common Port' becomes operational. 'always' : causing the participant to remain active all the time, even in the continued absence of partners. If the object changed to disabled(1) or onOperUp(3), the participant ceases operation immediately and receipt of MKPDUs with a matching CKN during a subsequent period of twice MKA lifetime will not cause the participant to become active once more.")


class _Ieee8021XKayMkaPartPrincipal_Type(TruthValue):
    """Custom type ieee8021XKayMkaPartPrincipal based on TruthValue"""
    defaultValue = 2


_Ieee8021XKayMkaPartPrincipal_Type.__name__ = "TruthValue"
_Ieee8021XKayMkaPartPrincipal_Object = MibTableColumn
ieee8021XKayMkaPartPrincipal = _Ieee8021XKayMkaPartPrincipal_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1, 8),
    _Ieee8021XKayMkaPartPrincipal_Type()
)
ieee8021XKayMkaPartPrincipal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartPrincipal.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartPrincipal.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartPrincipal.setDescription("This object is set 'true' if the participant is currently the principal actor.")


class _Ieee8021XKayMkaPartDistCKN_Type(Ieee8021XPaeCKNOrNull):
    """Custom type ieee8021XKayMkaPartDistCKN based on Ieee8021XPaeCKNOrNull"""
    defaultValue = OctetString("")


_Ieee8021XKayMkaPartDistCKN_Type.__name__ = "Ieee8021XPaeCKNOrNull"
_Ieee8021XKayMkaPartDistCKN_Object = MibTableColumn
ieee8021XKayMkaPartDistCKN = _Ieee8021XKayMkaPartDistCKN_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1, 9),
    _Ieee8021XKayMkaPartDistCKN_Type()
)
ieee8021XKayMkaPartDistCKN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartDistCKN.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartDistCKN.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartDistCKN.setDescription("The CKN for the last CAK distributed either by the actor or one of its partners. Empty string for this object will be provided if this participant has not been used to distribute a CAK or the participant is not active, i.e. the object ieee8021XKayMkaPartActive in the same row is 'false'.")
_Ieee8021XKayMkaPartRowStatus_Type = RowStatus
_Ieee8021XKayMkaPartRowStatus_Object = MibTableColumn
ieee8021XKayMkaPartRowStatus = _Ieee8021XKayMkaPartRowStatus_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 2, 1, 10),
    _Ieee8021XKayMkaPartRowStatus_Type()
)
ieee8021XKayMkaPartRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartRowStatus.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPartRowStatus.setDescription("The object to create the parameters for the supported participant information in the system. If the participant information is from downloaded policies, this object is 'active'.")
_Ieee8021XKayMkaPeerListTable_Object = MibTable
ieee8021XKayMkaPeerListTable = _Ieee8021XKayMkaPeerListTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 3)
)
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListTable.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListTable.setDescription("A table containing the lists of Live Peers and Potential Peers, for all MKA instances for which the KaY is active.")
_Ieee8021XKayMkaPeerListEntry_Object = MibTableRow
ieee8021XKayMkaPeerListEntry = _Ieee8021XKayMkaPeerListEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 3, 1)
)
ieee8021XKayMkaPeerListEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
    (0, "IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartCKN"),
    (0, "IEEE8021X-PAE-MIB", "ieee8021XKayMkaPeerListMI"),
)
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListEntry.setDescription("A table entry for one of the peers for one of the MKA instances for which this KaY is an active participant.")
_Ieee8021XKayMkaPeerListMI_Type = Ieee8021XMkaMI
_Ieee8021XKayMkaPeerListMI_Object = MibTableColumn
ieee8021XKayMkaPeerListMI = _Ieee8021XKayMkaPeerListMI_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 3, 1, 1),
    _Ieee8021XKayMkaPeerListMI_Type()
)
ieee8021XKayMkaPeerListMI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListMI.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListMI.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListMI.setDescription("The peer entry's MI information in the peer list of this active participant in MKA protocol.")
_Ieee8021XKayMkaPeerListMN_Type = Ieee8021XMkaMN
_Ieee8021XKayMkaPeerListMN_Object = MibTableColumn
ieee8021XKayMkaPeerListMN = _Ieee8021XKayMkaPeerListMN_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 3, 1, 2),
    _Ieee8021XKayMkaPeerListMN_Type()
)
ieee8021XKayMkaPeerListMN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListMN.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListMN.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListMN.setDescription("The peer entry's latest MN information in the peer list of this active participant in MKA protocol.")


class _Ieee8021XKayMkaPeerListType_Type(Integer32):
    """Custom type ieee8021XKayMkaPeerListType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("livePeerList", 1),
          ("potentialPeerList", 2))
    )


_Ieee8021XKayMkaPeerListType_Type.__name__ = "Integer32"
_Ieee8021XKayMkaPeerListType_Object = MibTableColumn
ieee8021XKayMkaPeerListType = _Ieee8021XKayMkaPeerListType_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 3, 1, 3),
    _Ieee8021XKayMkaPeerListType_Type()
)
ieee8021XKayMkaPeerListType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListType.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListType.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListType.setDescription("The peer entry's type in the peer list of this active participant in MKA protocol. 'livePeerList' : the peer entry is in the Live Peer List. 'potentialPeerList' : the peer entry is in the Potential Peer List.")
_Ieee8021XKayMkaPeerListSCI_Type = SecySCI
_Ieee8021XKayMkaPeerListSCI_Object = MibTableColumn
ieee8021XKayMkaPeerListSCI = _Ieee8021XKayMkaPeerListSCI_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 6, 3, 1, 4),
    _Ieee8021XKayMkaPeerListSCI_Type()
)
ieee8021XKayMkaPeerListSCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListSCI.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListSCI.setReference("IEEE 802.1X Clause 9.16, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XKayMkaPeerListSCI.setDescription("The SCI information of the peer entry in the peer list of this active participant in MKA protocol.")
_Ieee8021XPaeNetworkIdentifier_ObjectIdentity = ObjectIdentity
ieee8021XPaeNetworkIdentifier = _Ieee8021XPaeNetworkIdentifier_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7)
)
_Ieee8021XNidConfigTable_Object = MibTable
ieee8021XNidConfigTable = _Ieee8021XNidConfigTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 1)
)
if mibBuilder.loadTexts:
    ieee8021XNidConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XNidConfigTable.setReference("802.1X Clause 8, Figure 8-6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XNidConfigTable.setDescription("A table that contains the configuration objects for the network announcement information for the Logon Process. The detail operation of the Logon Process can vary depending on the port-based network access control applications, and on the capabilities supported by that implementation including, for example, network discovery and roaming. This table specifies control variables that facilitate behaviors that are potentially useful in a range of applications. Implementations may use and augment the variables specified, or may use variables specific to the implementation. For the writeable objects in this table, the configured value shall be stored in persistent memory and remain unchanged across a re-initialization of the management system of the entity.")
_Ieee8021XNidConfigEntry_Object = MibTableRow
ieee8021XNidConfigEntry = _Ieee8021XNidConfigEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 1, 1)
)
ieee8021XNidConfigEntry.setIndexNames(
    (1, "IEEE8021X-PAE-MIB", "ieee8021XNidNID"),
)
if mibBuilder.loadTexts:
    ieee8021XNidConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XNidConfigEntry.setDescription("An entry contains network announcement parameters for a NID.")
_Ieee8021XNidNID_Type = Ieee8021XPaeNID
_Ieee8021XNidNID_Object = MibTableColumn
ieee8021XNidNID = _Ieee8021XNidNID_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 1, 1, 1),
    _Ieee8021XNidNID_Type()
)
ieee8021XNidNID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ieee8021XNidNID.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XNidNID.setReference("802.1X Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XNidNID.setDescription("The network identifier to identify NID configuration in the PAE.")


class _Ieee8021XNidUseEap_Type(Integer32):
    """Custom type ieee8021XNidUseEap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("never", 1),
          ("immediate", 2),
          ("mkaFail", 3))
    )


_Ieee8021XNidUseEap_Type.__name__ = "Integer32"
_Ieee8021XNidUseEap_Object = MibTableColumn
ieee8021XNidUseEap = _Ieee8021XNidUseEap_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 1, 1, 2),
    _Ieee8021XNidUseEap_Type()
)
ieee8021XNidUseEap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XNidUseEap.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XNidUseEap.setReference("802.1X Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XNidUseEap.setDescription("Determines when the Logon Process will initiate EAP, if the Supplicant and or Authenticator are enabled, and takes one of the following values: 'never' : Never. 'immediate' : Immediately, concurrently with the use of MKA with any cached CAK(s). 'mkaFail' : Not until MKA has failed, if a prior CAK has been cached.")


class _Ieee8021XNidUnauthAllowed_Type(Integer32):
    """Custom type ieee8021XNidUnauthAllowed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("never", 1),
          ("immediate", 2),
          ("authFail", 3))
    )


_Ieee8021XNidUnauthAllowed_Type.__name__ = "Integer32"
_Ieee8021XNidUnauthAllowed_Object = MibTableColumn
ieee8021XNidUnauthAllowed = _Ieee8021XNidUnauthAllowed_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 1, 1, 3),
    _Ieee8021XNidUnauthAllowed_Type()
)
ieee8021XNidUnauthAllowed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XNidUnauthAllowed.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XNidUnauthAllowed.setReference("802.1X Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XNidUnauthAllowed.setDescription("Determines when the Logon Process will tell the CP state machine to provide unauthenticated connectivity, and takes one of the following values: 'never' : Never. 'immediate' : Immediately, independently of any current or future attempts to authenticate using the PAE or MKA. 'authFail' : Not until an attempt has been made to authenticate using EAP, unless neither the Supplicant nor the Authenticator is enabled, and MKA has attempted to use any cached CAK (unless the KaY is not enabled).")


class _Ieee8021XNidUnsecuredAllowed_Type(Integer32):
    """Custom type ieee8021XNidUnsecuredAllowed based on Integer32"""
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
        *(("never", 1),
          ("immediate", 2),
          ("mkaFail", 3),
          ("mkaServer", 4))
    )


_Ieee8021XNidUnsecuredAllowed_Type.__name__ = "Integer32"
_Ieee8021XNidUnsecuredAllowed_Object = MibTableColumn
ieee8021XNidUnsecuredAllowed = _Ieee8021XNidUnsecuredAllowed_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 1, 1, 4),
    _Ieee8021XNidUnsecuredAllowed_Type()
)
ieee8021XNidUnsecuredAllowed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XNidUnsecuredAllowed.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XNidUnsecuredAllowed.setReference("802.1X Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XNidUnsecuredAllowed.setDescription("Determines when the Logon Process will tell the CP state machine to provide authenticated but unsecured connectivity, takes one of the following values: 'never' : Never. 'immediate' : Immediately, to provide connectivity concurrently with the use of MKA with any CAK acquired through EAP. 'mkaFail' : Not until MKA has failed, or is not enabled. 'mkaServer' : Only if directed by the MKA server.")
_Ieee8021XNidUnauthenticatedAccess_Type = Ieee8021XPaeNIDUnauthenticatedStatus
_Ieee8021XNidUnauthenticatedAccess_Object = MibTableColumn
ieee8021XNidUnauthenticatedAccess = _Ieee8021XNidUnauthenticatedAccess_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 1, 1, 5),
    _Ieee8021XNidUnauthenticatedAccess_Type()
)
ieee8021XNidUnauthenticatedAccess.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XNidUnauthenticatedAccess.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XNidUnauthenticatedAccess.setReference("802.1X Clause 12.5, Clause 10.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XNidUnauthenticatedAccess.setDescription("The configured access capability of the port's clients without authentication in this NID.")
_Ieee8021XNidAccessCapabilities_Type = Ieee8021XPaeNIDCapabilites
_Ieee8021XNidAccessCapabilities_Object = MibTableColumn
ieee8021XNidAccessCapabilities = _Ieee8021XNidAccessCapabilities_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 1, 1, 6),
    _Ieee8021XNidAccessCapabilities_Type()
)
ieee8021XNidAccessCapabilities.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XNidAccessCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XNidAccessCapabilities.setReference("802.1X Clause 12.5, Clause 10.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XNidAccessCapabilities.setDescription("The authentication and protection capabilities supported for the NID.")
_Ieee8021XNidKMD_Type = Ieee8021XPaeKMD
_Ieee8021XNidKMD_Object = MibTableColumn
ieee8021XNidKMD = _Ieee8021XNidKMD_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 1, 1, 7),
    _Ieee8021XNidKMD_Type()
)
ieee8021XNidKMD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XNidKMD.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XNidKMD.setReference("802.1X Clause 10.4, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XNidKMD.setDescription("The configured KMD information for this NID.")
_Ieee8021XNidRowStatus_Type = RowStatus
_Ieee8021XNidRowStatus_Object = MibTableColumn
ieee8021XNidRowStatus = _Ieee8021XNidRowStatus_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 1, 1, 8),
    _Ieee8021XNidRowStatus_Type()
)
ieee8021XNidRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ieee8021XNidRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XNidRowStatus.setReference("802.1X Clause 10.4, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XNidRowStatus.setDescription("The object to create the parameters for the supported Network Announcement information in the system. If the Network Announcement information of the entry is from downloaded policies, this object is 'active'.")
_Ieee8021XAnnounceTable_Object = MibTable
ieee8021XAnnounceTable = _Ieee8021XAnnounceTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 2)
)
if mibBuilder.loadTexts:
    ieee8021XAnnounceTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnounceTable.setReference("802.1X Clause 8, Figure 8-6, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnounceTable.setDescription("A table contains the status information that the Announcers announce in the network announcement of the PAE system. This table will be instantiated if the object ieee8021XPaePortAnnouncerEnable in the corresponding entry of the ieee8021XPaePortTable is 'true'.")
_Ieee8021XAnnounceEntry_Object = MibTableRow
ieee8021XAnnounceEntry = _Ieee8021XAnnounceEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 2, 1)
)
ieee8021XAnnounceEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
    (1, "IEEE8021X-PAE-MIB", "ieee8021XAnnounceNID"),
)
if mibBuilder.loadTexts:
    ieee8021XAnnounceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnounceEntry.setDescription("An entry contains an Announcer's status information.")
_Ieee8021XAnnounceNID_Type = Ieee8021XPaeNID
_Ieee8021XAnnounceNID_Object = MibTableColumn
ieee8021XAnnounceNID = _Ieee8021XAnnounceNID_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 2, 1, 1),
    _Ieee8021XAnnounceNID_Type()
)
ieee8021XAnnounceNID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ieee8021XAnnounceNID.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnounceNID.setReference("802.1X Clause 10.4, Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnounceNID.setDescription("The NID information to identify a transmitting network announcement for the PAE.")
_Ieee8021XAnnounceAccessStatus_Type = Ieee8021XPaeNIDAccessStatus
_Ieee8021XAnnounceAccessStatus_Object = MibTableColumn
ieee8021XAnnounceAccessStatus = _Ieee8021XAnnounceAccessStatus_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 2, 1, 2),
    _Ieee8021XAnnounceAccessStatus_Type()
)
ieee8021XAnnounceAccessStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAnnounceAccessStatus.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnounceAccessStatus.setReference("802.1X Clause 10.4, Clause 10.1, Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnounceAccessStatus.setDescription("The object information reflects connectivity as a result of authentication attempts of this NID for this Announcer.")
_Ieee8021XAnnouncementTable_Object = MibTable
ieee8021XAnnouncementTable = _Ieee8021XAnnouncementTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 3)
)
if mibBuilder.loadTexts:
    ieee8021XAnnouncementTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementTable.setReference("802.1X Clause 10.4, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementTable.setDescription("A table contains the status information that the Listeners receive in the network announcement of the PAE system. This table will be instantiated if the object ieee8021XPaePortListenerEnable in the corresponding entry of the ieee8021XPaePortTable is 'true'.")
_Ieee8021XAnnouncementEntry_Object = MibTableRow
ieee8021XAnnouncementEntry = _Ieee8021XAnnouncementEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 3, 1)
)
ieee8021XAnnouncementEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
    (1, "IEEE8021X-PAE-MIB", "ieee8021XAnnouncementNID"),
)
if mibBuilder.loadTexts:
    ieee8021XAnnouncementEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementEntry.setDescription("An entry contains a Listener's status information.")
_Ieee8021XAnnouncementNID_Type = Ieee8021XPaeNID
_Ieee8021XAnnouncementNID_Object = MibTableColumn
ieee8021XAnnouncementNID = _Ieee8021XAnnouncementNID_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 3, 1, 1),
    _Ieee8021XAnnouncementNID_Type()
)
ieee8021XAnnouncementNID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementNID.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementNID.setReference("802.1X Clause 10.4, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementNID.setDescription("The NID information to identify a received network announcement for the PAE.")
_Ieee8021XAnnouncementKMD_Type = Ieee8021XPaeKMD
_Ieee8021XAnnouncementKMD_Object = MibTableColumn
ieee8021XAnnouncementKMD = _Ieee8021XAnnouncementKMD_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 3, 1, 2),
    _Ieee8021XAnnouncementKMD_Type()
)
ieee8021XAnnouncementKMD.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementKMD.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementKMD.setReference("802.1X Clause 10.4, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementKMD.setDescription("The KMD information for this received network announcement of the PAE.")
_Ieee8021XAnnouncementSpecific_Type = TruthValue
_Ieee8021XAnnouncementSpecific_Object = MibTableColumn
ieee8021XAnnouncementSpecific = _Ieee8021XAnnouncementSpecific_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 3, 1, 3),
    _Ieee8021XAnnouncementSpecific_Type()
)
ieee8021XAnnouncementSpecific.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementSpecific.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementSpecific.setReference("802.1X Clause 10.1, 10.4, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementSpecific.setDescription("This object indicates the received announcement information was specific to the receiving PAE, not generic for all systems attached to the LAN.")
_Ieee8021XAnnouncementAccessStatus_Type = Ieee8021XPaeNIDAccessStatus
_Ieee8021XAnnouncementAccessStatus_Object = MibTableColumn
ieee8021XAnnouncementAccessStatus = _Ieee8021XAnnouncementAccessStatus_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 3, 1, 4),
    _Ieee8021XAnnouncementAccessStatus_Type()
)
ieee8021XAnnouncementAccessStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementAccessStatus.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementAccessStatus.setReference("802.1X Clause 10.4, Clause 10.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementAccessStatus.setDescription("The object information reflects connectivity as a result of authentication attempts for this received network announcement of the PAE.")
_Ieee8021XAnnouncementAccessRequested_Type = TruthValue
_Ieee8021XAnnouncementAccessRequested_Object = MibTableColumn
ieee8021XAnnouncementAccessRequested = _Ieee8021XAnnouncementAccessRequested_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 3, 1, 5),
    _Ieee8021XAnnouncementAccessRequested_Type()
)
ieee8021XAnnouncementAccessRequested.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementAccessRequested.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementAccessRequested.setReference("802.1X Clause 10.4, Clause 10.1, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementAccessRequested.setDescription("The authenticated access has been requested for this particular NID or not.")
_Ieee8021XAnnouncementUnauthAccess_Type = Ieee8021XPaeNIDUnauthenticatedStatus
_Ieee8021XAnnouncementUnauthAccess_Object = MibTableColumn
ieee8021XAnnouncementUnauthAccess = _Ieee8021XAnnouncementUnauthAccess_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 3, 1, 6),
    _Ieee8021XAnnouncementUnauthAccess_Type()
)
ieee8021XAnnouncementUnauthAccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementUnauthAccess.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementUnauthAccess.setReference("802.1X Clause 10.1, Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementUnauthAccess.setDescription("The access capability of the port's clients without authentication in this received network announcement of the PAE. 'openAccess', 'limitedAccess' should not be returned if the object ieee8021XNidUnauthAllowed is 'immediate'.")
_Ieee8021XAnnouncementCapabilities_Type = Ieee8021XPaeNIDCapabilites
_Ieee8021XAnnouncementCapabilities_Object = MibTableColumn
ieee8021XAnnouncementCapabilities = _Ieee8021XAnnouncementCapabilities_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 3, 1, 7),
    _Ieee8021XAnnouncementCapabilities_Type()
)
ieee8021XAnnouncementCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCapabilities.setReference("802.1X Clause 10.1, Clause 12.5, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCapabilities.setDescription("The announcement capabilities of this received network announcement for this PAE.")
_Ieee8021XAnnouncementCipherSuitesTable_Object = MibTable
ieee8021XAnnouncementCipherSuitesTable = _Ieee8021XAnnouncementCipherSuitesTable_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 4)
)
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherSuitesTable.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherSuitesTable.setReference("802.1X Clause 10.4, Clause 11.13.3, Figure 11-21, Figure 12-3")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherSuitesTable.setDescription("A table contains the Cipher Suites information that the Listeners receive in the network announcement of the PAE system. This table will be instantiated if the object ieee8021XPaePortListenerEnable in the corresponding entry of the ieee8021XPaePortTable is 'true'.")
_Ieee8021XAnnouncementCipherSuitesEntry_Object = MibTableRow
ieee8021XAnnouncementCipherSuitesEntry = _Ieee8021XAnnouncementCipherSuitesEntry_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 4, 1)
)
ieee8021XAnnouncementCipherSuitesEntry.setIndexNames(
    (0, "IEEE8021X-PAE-MIB", "ieee8021XPaePortNumber"),
    (0, "IEEE8021X-PAE-MIB", "ieee8021XAnnouncementNID"),
    (0, "IEEE8021X-PAE-MIB", "ieee8021XAnnouncementCipherSuite"),
)
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherSuitesEntry.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherSuitesEntry.setDescription("An entry contains the Cipher Suite information which a Listener has reveived from network announcement.")


class _Ieee8021XAnnouncementCipherSuite_Type(OctetString):
    """Custom type ieee8021XAnnouncementCipherSuite based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8


_Ieee8021XAnnouncementCipherSuite_Type.__name__ = "OctetString"
_Ieee8021XAnnouncementCipherSuite_Object = MibTableColumn
ieee8021XAnnouncementCipherSuite = _Ieee8021XAnnouncementCipherSuite_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 4, 1, 1),
    _Ieee8021XAnnouncementCipherSuite_Type()
)
ieee8021XAnnouncementCipherSuite.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherSuite.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherSuite.setReference("802.1X Clause 10.4, Figure 12-3, 802.1AE-2006 Clause 14")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherSuite.setDescription("The identifier for the announced cipher suite. This is a global unique 64-bit (EUI-64) identifier to identify a cipher suite.")


class _Ieee8021XAnnouncementCipherCapability_Type(Unsigned32):
    """Custom type ieee8021XAnnouncementCipherCapability based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ieee8021XAnnouncementCipherCapability_Type.__name__ = "Unsigned32"
_Ieee8021XAnnouncementCipherCapability_Object = MibTableColumn
ieee8021XAnnouncementCipherCapability = _Ieee8021XAnnouncementCipherCapability_Object(
    (1, 3, 111, 2, 802, 1, 1, 15, 1, 7, 4, 1, 2),
    _Ieee8021XAnnouncementCipherCapability_Type()
)
ieee8021XAnnouncementCipherCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherCapability.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherCapability.setReference("802.1X Clause 11.13.3, Figure 11-21")
if mibBuilder.loadTexts:
    ieee8021XAnnouncementCipherCapability.setDescription("The capability of a Cipher Suite received from the network announcement by the Listener. A 2 octets Cipher Suite dependent implementation capability field precedes each Cipher Suite reference number. If the Cipher Suite, ieee8021XAnnouncementCipherSuite, identifies the Default Cipher Suite (specified in IEEE Std 802.1AE), the two least significant bits of the implementation capability field encode the MACsec Capability parameter specified in Table 11-7 and the fourteen more significant bits are as 0 and ignored on receipt.")
_Ieee8021XPaeMIBConformance_ObjectIdentity = ObjectIdentity
ieee8021XPaeMIBConformance = _Ieee8021XPaeMIBConformance_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 2)
)
_Ieee8021XPaeCompliances_ObjectIdentity = ObjectIdentity
ieee8021XPaeCompliances = _Ieee8021XPaeCompliances_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 1)
)
_Ieee8021XPaeGroups_ObjectIdentity = ObjectIdentity
ieee8021XPaeGroups = _Ieee8021XPaeGroups_ObjectIdentity(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2)
)

# Managed Objects groups

ieee8021XPaeSystemGroup = ObjectGroup(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2, 1)
)
ieee8021XPaeSystemGroup.setObjects(
      *(("IEEE8021X-PAE-MIB", "ieee8021XPaeSysAccessControl"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeSysAnnouncements"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeSysEapolVersion"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeSysMkaVersion"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortType"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeControlledPortNumber"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeUncontrolledPortNumber"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeCommonPortNumber"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortInitialize"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortCapabilities"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortVirtualPortsEnable"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortMaxVirtualPorts"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortCurrentVirtualPorts"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortVirtualPortStart"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortVirtualPortPeerMAC"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortLogonEnable"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortAuthenticatorEnable"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortSupplicantEnable"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortKayMkaEnable"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortAnnouncerEnable"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortListenerEnable"))
)
if mibBuilder.loadTexts:
    ieee8021XPaeSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeSystemGroup.setDescription("A collection of objects providing system information for a PAE system and a PAE port status and control information.")

ieee8021XPacGroup = ObjectGroup(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2, 2)
)
ieee8021XPacGroup.setObjects(
      *(("IEEE8021X-PAE-MIB", "ieee8021XPacPortAdminPt2PtMAC"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPacPortOperPt2PtMAC"))
)
if mibBuilder.loadTexts:
    ieee8021XPacGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPacGroup.setDescription("A collection of objects providing information of a PAC in the system.")

ieee8021XPaeLogonGroup = ObjectGroup(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2, 3)
)
ieee8021XPaeLogonGroup.setObjects(
      *(("IEEE8021X-PAE-MIB", "ieee8021XPaePortLogonConnectStatus"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortPortValid"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortSessionOctetsRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortSessionOctetsTx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortSessionPktsRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortSessionPktsTx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortSessionId"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortSessionStartTime"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortSessionIntervalTime"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortSessionTerminate"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaePortSessionUserName"))
)
if mibBuilder.loadTexts:
    ieee8021XPaeLogonGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeLogonGroup.setDescription("A collection of objects providing information of a Logon Process in the system.")

ieee8021XPaeAuthConfigGroup = ObjectGroup(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2, 4)
)
ieee8021XPaeAuthConfigGroup.setObjects(
      *(("IEEE8021X-PAE-MIB", "ieee8021XAuthPaeAuthenticate"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAuthPaeAuthenticated"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAuthPaeFailed"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAuthPaeReAuthEnabled"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAuthPaeQuietPeriod"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAuthPaeReauthPeriod"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAuthPaeRetryMax"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAuthPaeRetryCount"))
)
if mibBuilder.loadTexts:
    ieee8021XPaeAuthConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeAuthConfigGroup.setDescription("A collection of objects providing configuration information of an Authenticator in the system.")

ieee8021XPaeSuppConfigGroup = ObjectGroup(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2, 5)
)
ieee8021XPaeSuppConfigGroup.setObjects(
      *(("IEEE8021X-PAE-MIB", "ieee8021XSuppPaeAuthenticate"),
        ("IEEE8021X-PAE-MIB", "ieee8021XSuppPaeAuthenticated"),
        ("IEEE8021X-PAE-MIB", "ieee8021XSuppPaeFailed"),
        ("IEEE8021X-PAE-MIB", "ieee8021XSuppPaeHelloPeriod"),
        ("IEEE8021X-PAE-MIB", "ieee8021XSuppPaeRetryMax"),
        ("IEEE8021X-PAE-MIB", "ieee8021XSuppPaeRetryCount"))
)
if mibBuilder.loadTexts:
    ieee8021XPaeSuppConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeSuppConfigGroup.setDescription("A collection of objects providing configuration information of a Supplicant in the system.")

ieee8021XPaeEapolStatsGroup = ObjectGroup(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2, 6)
)
ieee8021XPaeEapolStatsGroup.setObjects(
      *(("IEEE8021X-PAE-MIB", "ieee8021XEapolInvalidFramesRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolEapLengthErrorFramesRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolAnnouncementFramesRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolAnnouncementReqFramesRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolPortUnavailableFramesRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolStartFramesRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolEapFramesRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolLogoffFramesRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolMkNoCknFramesRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolMkInvalidFramesRx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolLastRxFrameVersion"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolLastRxFrameSource"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolSuppEapFramesTx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolLogoffFramesTx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolAnnouncementFramesTx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolAnnouncementReqFramesTx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolStartFramesTx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolAuthEapFramesTx"),
        ("IEEE8021X-PAE-MIB", "ieee8021XEapolMkaFramesTx"))
)
if mibBuilder.loadTexts:
    ieee8021XPaeEapolStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeEapolStatsGroup.setDescription("A collection of objects providing counters and diagnostic information for the EAPOL in the system.")

ieee8021XPaeKaYMkaGroup = ObjectGroup(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2, 7)
)
ieee8021XPaeKaYMkaGroup.setObjects(
      *(("IEEE8021X-PAE-MIB", "ieee8021XKayMkaActive"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaAuthenticated"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaSecured"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaFailed"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaActorSCI"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaActorsPriority"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaKeyServerPriority"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaKeyServerSCI"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayAllowedJoinGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayAllowedFormGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayCreateNewGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMacSecCapability"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMacSecDesired"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMacSecProtect"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMacSecReplayProtect"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMacSecValidate"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMacSecConfidentialityOffset"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaTxKN"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaTxAN"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaRxKN"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaRxAN"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartKMD"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartNID"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartCached"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartActive"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartRetain"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartActivateControl"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartPrincipal"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartDistCKN"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPartRowStatus"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPeerListMN"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPeerListType"),
        ("IEEE8021X-PAE-MIB", "ieee8021XKayMkaPeerListSCI"))
)
if mibBuilder.loadTexts:
    ieee8021XPaeKaYMkaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeKaYMkaGroup.setDescription("A collection of objects providing monitoring and controlling information of a KaY MKA in the system.")

ieee8021XPaeNetworkIdentifierGroup = ObjectGroup(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2, 8)
)
ieee8021XPaeNetworkIdentifierGroup.setObjects(
      *(("IEEE8021X-PAE-MIB", "ieee8021XLogonNIDConnectedNID"),
        ("IEEE8021X-PAE-MIB", "ieee8021XLogonNIDRequestedNID"),
        ("IEEE8021X-PAE-MIB", "ieee8021XLogonNIDSelectedNID"),
        ("IEEE8021X-PAE-MIB", "ieee8021XNidUseEap"),
        ("IEEE8021X-PAE-MIB", "ieee8021XNidUnauthAllowed"),
        ("IEEE8021X-PAE-MIB", "ieee8021XNidUnsecuredAllowed"),
        ("IEEE8021X-PAE-MIB", "ieee8021XNidUnauthenticatedAccess"),
        ("IEEE8021X-PAE-MIB", "ieee8021XNidAccessCapabilities"),
        ("IEEE8021X-PAE-MIB", "ieee8021XNidKMD"),
        ("IEEE8021X-PAE-MIB", "ieee8021XNidRowStatus"))
)
if mibBuilder.loadTexts:
    ieee8021XPaeNetworkIdentifierGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeNetworkIdentifierGroup.setDescription("A collection of objects providing monitoring and controlling information of an NID in the system.")

ieee8021XPaeAnnouncerGroup = ObjectGroup(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2, 9)
)
ieee8021XPaeAnnouncerGroup.setObjects(
    ("IEEE8021X-PAE-MIB", "ieee8021XAnnounceAccessStatus")
)
if mibBuilder.loadTexts:
    ieee8021XPaeAnnouncerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeAnnouncerGroup.setDescription("A collection of objects providing status information for an Announcer in the system.")

ieee8021XPaeListenerGroup = ObjectGroup(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 2, 10)
)
ieee8021XPaeListenerGroup.setObjects(
      *(("IEEE8021X-PAE-MIB", "ieee8021XAnnouncementKMD"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAnnouncementSpecific"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAnnouncementAccessStatus"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAnnouncementAccessRequested"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAnnouncementUnauthAccess"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAnnouncementCapabilities"),
        ("IEEE8021X-PAE-MIB", "ieee8021XAnnouncementCipherCapability"))
)
if mibBuilder.loadTexts:
    ieee8021XPaeListenerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ieee8021XPaeListenerGroup.setDescription("A collection of objects providing status information for a Listener in the system.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ieee8021XPaeCompliance = ModuleCompliance(
    (1, 3, 111, 2, 802, 1, 1, 15, 2, 1, 1)
)
ieee8021XPaeCompliance.setObjects(
      *(("IEEE8021X-PAE-MIB", "ieee8021XPaeSystemGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeLogonGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeEapolStatsGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPacGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeAuthConfigGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeSuppConfigGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeKaYMkaGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeNetworkIdentifierGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeAnnouncerGroup"),
        ("IEEE8021X-PAE-MIB", "ieee8021XPaeListenerGroup"))
)
if mibBuilder.loadTexts:
    ieee8021XPaeCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ieee8021XPaeCompliance.setDescription("The compliance statement for device support of Port Access Control.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IEEE8021X-PAE-MIB",
    **{"Ieee8021XPaeCKN": Ieee8021XPaeCKN,
       "Ieee8021XPaeCKNOrNull": Ieee8021XPaeCKNOrNull,
       "Ieee8021XPaeKMD": Ieee8021XPaeKMD,
       "Ieee8021XPaeNID": Ieee8021XPaeNID,
       "Ieee8021XPaeNIDOrNull": Ieee8021XPaeNIDOrNull,
       "Ieee8021XMkaKeyServerPriority": Ieee8021XMkaKeyServerPriority,
       "Ieee8021XMkaMI": Ieee8021XMkaMI,
       "Ieee8021XMkaMN": Ieee8021XMkaMN,
       "Ieee8021XMkaKN": Ieee8021XMkaKN,
       "Ieee8021XPaeNIDCapabilites": Ieee8021XPaeNIDCapabilites,
       "Ieee8021XPaeNIDAccessStatus": Ieee8021XPaeNIDAccessStatus,
       "Ieee8021XPaeNIDUnauthenticatedStatus": Ieee8021XPaeNIDUnauthenticatedStatus,
       "ieee8021XPaeMIB": ieee8021XPaeMIB,
       "ieee8021XPaeMIBNotifications": ieee8021XPaeMIBNotifications,
       "ieee8021XPaeMIBObjects": ieee8021XPaeMIBObjects,
       "ieee8021XPaeSystem": ieee8021XPaeSystem,
       "ieee8021XPaeSysAccessControl": ieee8021XPaeSysAccessControl,
       "ieee8021XPaeSysAnnouncements": ieee8021XPaeSysAnnouncements,
       "ieee8021XPaeSysEapolVersion": ieee8021XPaeSysEapolVersion,
       "ieee8021XPaeSysMkaVersion": ieee8021XPaeSysMkaVersion,
       "ieee8021XPaePortTable": ieee8021XPaePortTable,
       "ieee8021XPaePortEntry": ieee8021XPaePortEntry,
       "ieee8021XPaePortNumber": ieee8021XPaePortNumber,
       "ieee8021XPaePortType": ieee8021XPaePortType,
       "ieee8021XPaeControlledPortNumber": ieee8021XPaeControlledPortNumber,
       "ieee8021XPaeUncontrolledPortNumber": ieee8021XPaeUncontrolledPortNumber,
       "ieee8021XPaeCommonPortNumber": ieee8021XPaeCommonPortNumber,
       "ieee8021XPaePortInitialize": ieee8021XPaePortInitialize,
       "ieee8021XPaePortCapabilities": ieee8021XPaePortCapabilities,
       "ieee8021XPaePortVirtualPortsEnable": ieee8021XPaePortVirtualPortsEnable,
       "ieee8021XPaePortMaxVirtualPorts": ieee8021XPaePortMaxVirtualPorts,
       "ieee8021XPaePortCurrentVirtualPorts": ieee8021XPaePortCurrentVirtualPorts,
       "ieee8021XPaePortVirtualPortStart": ieee8021XPaePortVirtualPortStart,
       "ieee8021XPaePortVirtualPortPeerMAC": ieee8021XPaePortVirtualPortPeerMAC,
       "ieee8021XPaePortLogonEnable": ieee8021XPaePortLogonEnable,
       "ieee8021XPaePortAuthenticatorEnable": ieee8021XPaePortAuthenticatorEnable,
       "ieee8021XPaePortSupplicantEnable": ieee8021XPaePortSupplicantEnable,
       "ieee8021XPaePortKayMkaEnable": ieee8021XPaePortKayMkaEnable,
       "ieee8021XPaePortAnnouncerEnable": ieee8021XPaePortAnnouncerEnable,
       "ieee8021XPaePortListenerEnable": ieee8021XPaePortListenerEnable,
       "ieee8021XPacPortTable": ieee8021XPacPortTable,
       "ieee8021XPacPortEntry": ieee8021XPacPortEntry,
       "ieee8021XPacPortControlledPortNumber": ieee8021XPacPortControlledPortNumber,
       "ieee8021XPacPortAdminPt2PtMAC": ieee8021XPacPortAdminPt2PtMAC,
       "ieee8021XPacPortOperPt2PtMAC": ieee8021XPacPortOperPt2PtMAC,
       "ieee8021XPaeLogon": ieee8021XPaeLogon,
       "ieee8021XPaePortLogonTable": ieee8021XPaePortLogonTable,
       "ieee8021XPaePortLogonEntry": ieee8021XPaePortLogonEntry,
       "ieee8021XPaePortLogonConnectStatus": ieee8021XPaePortLogonConnectStatus,
       "ieee8021XPaePortPortValid": ieee8021XPaePortPortValid,
       "ieee8021XPaePortSessionTable": ieee8021XPaePortSessionTable,
       "ieee8021XPaePortSessionEntry": ieee8021XPaePortSessionEntry,
       "ieee8021XPaeSessionControlledPortNumber": ieee8021XPaeSessionControlledPortNumber,
       "ieee8021XPaePortSessionOctetsRx": ieee8021XPaePortSessionOctetsRx,
       "ieee8021XPaePortSessionOctetsTx": ieee8021XPaePortSessionOctetsTx,
       "ieee8021XPaePortSessionPktsRx": ieee8021XPaePortSessionPktsRx,
       "ieee8021XPaePortSessionPktsTx": ieee8021XPaePortSessionPktsTx,
       "ieee8021XPaePortSessionId": ieee8021XPaePortSessionId,
       "ieee8021XPaePortSessionStartTime": ieee8021XPaePortSessionStartTime,
       "ieee8021XPaePortSessionIntervalTime": ieee8021XPaePortSessionIntervalTime,
       "ieee8021XPaePortSessionTerminate": ieee8021XPaePortSessionTerminate,
       "ieee8021XPaePortSessionUserName": ieee8021XPaePortSessionUserName,
       "ieee8021XLogonNIDTable": ieee8021XLogonNIDTable,
       "ieee8021XLogonNIDEntry": ieee8021XLogonNIDEntry,
       "ieee8021XLogonNIDConnectedNID": ieee8021XLogonNIDConnectedNID,
       "ieee8021XLogonNIDRequestedNID": ieee8021XLogonNIDRequestedNID,
       "ieee8021XLogonNIDSelectedNID": ieee8021XLogonNIDSelectedNID,
       "ieee8021XPaeAuthenticator": ieee8021XPaeAuthenticator,
       "ieee8021XAuthenticatorTable": ieee8021XAuthenticatorTable,
       "ieee8021XAuthenticatorEntry": ieee8021XAuthenticatorEntry,
       "ieee8021XAuthPaeAuthenticate": ieee8021XAuthPaeAuthenticate,
       "ieee8021XAuthPaeAuthenticated": ieee8021XAuthPaeAuthenticated,
       "ieee8021XAuthPaeFailed": ieee8021XAuthPaeFailed,
       "ieee8021XAuthPaeReAuthEnabled": ieee8021XAuthPaeReAuthEnabled,
       "ieee8021XAuthPaeQuietPeriod": ieee8021XAuthPaeQuietPeriod,
       "ieee8021XAuthPaeReauthPeriod": ieee8021XAuthPaeReauthPeriod,
       "ieee8021XAuthPaeRetryMax": ieee8021XAuthPaeRetryMax,
       "ieee8021XAuthPaeRetryCount": ieee8021XAuthPaeRetryCount,
       "ieee8021XPaeSupplicant": ieee8021XPaeSupplicant,
       "ieee8021XSupplicantTable": ieee8021XSupplicantTable,
       "ieee8021XSupplicantEntry": ieee8021XSupplicantEntry,
       "ieee8021XSuppPaeAuthenticate": ieee8021XSuppPaeAuthenticate,
       "ieee8021XSuppPaeAuthenticated": ieee8021XSuppPaeAuthenticated,
       "ieee8021XSuppPaeFailed": ieee8021XSuppPaeFailed,
       "ieee8021XSuppPaeHelloPeriod": ieee8021XSuppPaeHelloPeriod,
       "ieee8021XSuppPaeRetryMax": ieee8021XSuppPaeRetryMax,
       "ieee8021XSuppPaeRetryCount": ieee8021XSuppPaeRetryCount,
       "ieee8021XPaeEapol": ieee8021XPaeEapol,
       "ieee8021XEapolStatsTable": ieee8021XEapolStatsTable,
       "ieee8021XEapolStatsEntry": ieee8021XEapolStatsEntry,
       "ieee8021XEapolInvalidFramesRx": ieee8021XEapolInvalidFramesRx,
       "ieee8021XEapolEapLengthErrorFramesRx": ieee8021XEapolEapLengthErrorFramesRx,
       "ieee8021XEapolAnnouncementFramesRx": ieee8021XEapolAnnouncementFramesRx,
       "ieee8021XEapolAnnouncementReqFramesRx": ieee8021XEapolAnnouncementReqFramesRx,
       "ieee8021XEapolPortUnavailableFramesRx": ieee8021XEapolPortUnavailableFramesRx,
       "ieee8021XEapolStartFramesRx": ieee8021XEapolStartFramesRx,
       "ieee8021XEapolEapFramesRx": ieee8021XEapolEapFramesRx,
       "ieee8021XEapolLogoffFramesRx": ieee8021XEapolLogoffFramesRx,
       "ieee8021XEapolMkNoCknFramesRx": ieee8021XEapolMkNoCknFramesRx,
       "ieee8021XEapolMkInvalidFramesRx": ieee8021XEapolMkInvalidFramesRx,
       "ieee8021XEapolLastRxFrameVersion": ieee8021XEapolLastRxFrameVersion,
       "ieee8021XEapolLastRxFrameSource": ieee8021XEapolLastRxFrameSource,
       "ieee8021XEapolSuppEapFramesTx": ieee8021XEapolSuppEapFramesTx,
       "ieee8021XEapolLogoffFramesTx": ieee8021XEapolLogoffFramesTx,
       "ieee8021XEapolAnnouncementFramesTx": ieee8021XEapolAnnouncementFramesTx,
       "ieee8021XEapolAnnouncementReqFramesTx": ieee8021XEapolAnnouncementReqFramesTx,
       "ieee8021XEapolStartFramesTx": ieee8021XEapolStartFramesTx,
       "ieee8021XEapolAuthEapFramesTx": ieee8021XEapolAuthEapFramesTx,
       "ieee8021XEapolMkaFramesTx": ieee8021XEapolMkaFramesTx,
       "ieee8021XPaeKaY": ieee8021XPaeKaY,
       "ieee8021XKayMkaTable": ieee8021XKayMkaTable,
       "ieee8021XKayMkaEntry": ieee8021XKayMkaEntry,
       "ieee8021XKayMkaActive": ieee8021XKayMkaActive,
       "ieee8021XKayMkaAuthenticated": ieee8021XKayMkaAuthenticated,
       "ieee8021XKayMkaSecured": ieee8021XKayMkaSecured,
       "ieee8021XKayMkaFailed": ieee8021XKayMkaFailed,
       "ieee8021XKayMkaActorSCI": ieee8021XKayMkaActorSCI,
       "ieee8021XKayMkaActorsPriority": ieee8021XKayMkaActorsPriority,
       "ieee8021XKayMkaKeyServerPriority": ieee8021XKayMkaKeyServerPriority,
       "ieee8021XKayMkaKeyServerSCI": ieee8021XKayMkaKeyServerSCI,
       "ieee8021XKayAllowedJoinGroup": ieee8021XKayAllowedJoinGroup,
       "ieee8021XKayAllowedFormGroup": ieee8021XKayAllowedFormGroup,
       "ieee8021XKayCreateNewGroup": ieee8021XKayCreateNewGroup,
       "ieee8021XKayMacSecCapability": ieee8021XKayMacSecCapability,
       "ieee8021XKayMacSecDesired": ieee8021XKayMacSecDesired,
       "ieee8021XKayMacSecProtect": ieee8021XKayMacSecProtect,
       "ieee8021XKayMacSecReplayProtect": ieee8021XKayMacSecReplayProtect,
       "ieee8021XKayMacSecValidate": ieee8021XKayMacSecValidate,
       "ieee8021XKayMacSecConfidentialityOffset": ieee8021XKayMacSecConfidentialityOffset,
       "ieee8021XKayMkaTxKN": ieee8021XKayMkaTxKN,
       "ieee8021XKayMkaTxAN": ieee8021XKayMkaTxAN,
       "ieee8021XKayMkaRxKN": ieee8021XKayMkaRxKN,
       "ieee8021XKayMkaRxAN": ieee8021XKayMkaRxAN,
       "ieee8021XKayMkaParticipantTable": ieee8021XKayMkaParticipantTable,
       "ieee8021XKayMkaParticipantEntry": ieee8021XKayMkaParticipantEntry,
       "ieee8021XKayMkaPartCKN": ieee8021XKayMkaPartCKN,
       "ieee8021XKayMkaPartKMD": ieee8021XKayMkaPartKMD,
       "ieee8021XKayMkaPartNID": ieee8021XKayMkaPartNID,
       "ieee8021XKayMkaPartCached": ieee8021XKayMkaPartCached,
       "ieee8021XKayMkaPartActive": ieee8021XKayMkaPartActive,
       "ieee8021XKayMkaPartRetain": ieee8021XKayMkaPartRetain,
       "ieee8021XKayMkaPartActivateControl": ieee8021XKayMkaPartActivateControl,
       "ieee8021XKayMkaPartPrincipal": ieee8021XKayMkaPartPrincipal,
       "ieee8021XKayMkaPartDistCKN": ieee8021XKayMkaPartDistCKN,
       "ieee8021XKayMkaPartRowStatus": ieee8021XKayMkaPartRowStatus,
       "ieee8021XKayMkaPeerListTable": ieee8021XKayMkaPeerListTable,
       "ieee8021XKayMkaPeerListEntry": ieee8021XKayMkaPeerListEntry,
       "ieee8021XKayMkaPeerListMI": ieee8021XKayMkaPeerListMI,
       "ieee8021XKayMkaPeerListMN": ieee8021XKayMkaPeerListMN,
       "ieee8021XKayMkaPeerListType": ieee8021XKayMkaPeerListType,
       "ieee8021XKayMkaPeerListSCI": ieee8021XKayMkaPeerListSCI,
       "ieee8021XPaeNetworkIdentifier": ieee8021XPaeNetworkIdentifier,
       "ieee8021XNidConfigTable": ieee8021XNidConfigTable,
       "ieee8021XNidConfigEntry": ieee8021XNidConfigEntry,
       "ieee8021XNidNID": ieee8021XNidNID,
       "ieee8021XNidUseEap": ieee8021XNidUseEap,
       "ieee8021XNidUnauthAllowed": ieee8021XNidUnauthAllowed,
       "ieee8021XNidUnsecuredAllowed": ieee8021XNidUnsecuredAllowed,
       "ieee8021XNidUnauthenticatedAccess": ieee8021XNidUnauthenticatedAccess,
       "ieee8021XNidAccessCapabilities": ieee8021XNidAccessCapabilities,
       "ieee8021XNidKMD": ieee8021XNidKMD,
       "ieee8021XNidRowStatus": ieee8021XNidRowStatus,
       "ieee8021XAnnounceTable": ieee8021XAnnounceTable,
       "ieee8021XAnnounceEntry": ieee8021XAnnounceEntry,
       "ieee8021XAnnounceNID": ieee8021XAnnounceNID,
       "ieee8021XAnnounceAccessStatus": ieee8021XAnnounceAccessStatus,
       "ieee8021XAnnouncementTable": ieee8021XAnnouncementTable,
       "ieee8021XAnnouncementEntry": ieee8021XAnnouncementEntry,
       "ieee8021XAnnouncementNID": ieee8021XAnnouncementNID,
       "ieee8021XAnnouncementKMD": ieee8021XAnnouncementKMD,
       "ieee8021XAnnouncementSpecific": ieee8021XAnnouncementSpecific,
       "ieee8021XAnnouncementAccessStatus": ieee8021XAnnouncementAccessStatus,
       "ieee8021XAnnouncementAccessRequested": ieee8021XAnnouncementAccessRequested,
       "ieee8021XAnnouncementUnauthAccess": ieee8021XAnnouncementUnauthAccess,
       "ieee8021XAnnouncementCapabilities": ieee8021XAnnouncementCapabilities,
       "ieee8021XAnnouncementCipherSuitesTable": ieee8021XAnnouncementCipherSuitesTable,
       "ieee8021XAnnouncementCipherSuitesEntry": ieee8021XAnnouncementCipherSuitesEntry,
       "ieee8021XAnnouncementCipherSuite": ieee8021XAnnouncementCipherSuite,
       "ieee8021XAnnouncementCipherCapability": ieee8021XAnnouncementCipherCapability,
       "ieee8021XPaeMIBConformance": ieee8021XPaeMIBConformance,
       "ieee8021XPaeCompliances": ieee8021XPaeCompliances,
       "ieee8021XPaeCompliance": ieee8021XPaeCompliance,
       "ieee8021XPaeGroups": ieee8021XPaeGroups,
       "ieee8021XPaeSystemGroup": ieee8021XPaeSystemGroup,
       "ieee8021XPacGroup": ieee8021XPacGroup,
       "ieee8021XPaeLogonGroup": ieee8021XPaeLogonGroup,
       "ieee8021XPaeAuthConfigGroup": ieee8021XPaeAuthConfigGroup,
       "ieee8021XPaeSuppConfigGroup": ieee8021XPaeSuppConfigGroup,
       "ieee8021XPaeEapolStatsGroup": ieee8021XPaeEapolStatsGroup,
       "ieee8021XPaeKaYMkaGroup": ieee8021XPaeKaYMkaGroup,
       "ieee8021XPaeNetworkIdentifierGroup": ieee8021XPaeNetworkIdentifierGroup,
       "ieee8021XPaeAnnouncerGroup": ieee8021XPaeAnnouncerGroup,
       "ieee8021XPaeListenerGroup": ieee8021XPaeListenerGroup}
)
