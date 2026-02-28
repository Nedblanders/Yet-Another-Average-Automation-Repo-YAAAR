# SNMP MIB module (CISCO-LWAPP-LOCAL-AUTH-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-LOCAL-AUTH-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:45:49 2026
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

(cLWlanIndex,) = mibBuilder.importSymbols(
    "CISCO-LWAPP-WLAN-MIB",
    "cLWlanIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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

ciscoLwappLocalAuthMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 619)
)
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIB.setRevisions(
        ("2017-04-27 00:00",
         "2010-02-09 00:00",
         "2009-11-24 00:00",
         "2007-03-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIB.setLastUpdated("201704270000Z")
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central controllers, that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. Information provided by this MIB is used to manage Local authentication information on the controller. The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ + + + + + + + CC + + CC + + CC + + + + + + + +......+ +......+ +......+ .. . . .. . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ + + + + + + + + + AP + + AP + + AP + + AP + + + + + + + + + +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ + + + + + + + + + MN + + MN + + MN + + MN + + + + + + + + + +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends them to the controller to which it is logically connected. Gratuitous Probe Response (GPR) The Gratuitous Probe Response feature aids in conserving battery power of WLAN-enabled cell phones by providing a high rate packet on the order of tens of milliseconds such that these kind of phones can wake up and wait at predefined intervals, to reduce battery power. The GPR packet is transmitted from the AP at a predefined time interval. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the Central Controller. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Mobile Node and client are used interchangeably. Extensible Authentication Protocol ( EAP ) EAP is a universal authentication protocol used in wireless and PPP networks. It is defined by RFC 3748. EAP-Flexible Authentication ( EAP-FAST ) This protocol is used via secure tunneling for 802.1X EAP. Transport Layer Security ( TLS ) This is a cryptographic protocol which provides secure communication over the network. Protected Extensible Authentication Protocol ( PEAP ) PEAP is a method to securely transmit authentication information, including passwords, over wired or wireless networks. Lightweight Directory Access Protocol ( LDAP ) LDAP is a protocol used for obtaining directory services and runs over TCP/IP. REFERENCE [1] Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappLocalAuthMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappLocalAuthMIBNotifs = _CiscoLwappLocalAuthMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 0)
)
_CiscoLwappLocalAuthMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappLocalAuthMIBObjects = _CiscoLwappLocalAuthMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1)
)
_CllaConfig_ObjectIdentity = ObjectIdentity
cllaConfig = _CllaConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1)
)
_CllaLocalAuth_ObjectIdentity = ObjectIdentity
cllaLocalAuth = _CllaLocalAuth_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1)
)


class _CllaActiveTimeout_Type(Unsigned32):
    """Custom type cllaActiveTimeout based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3600),
    )


_CllaActiveTimeout_Type.__name__ = "Unsigned32"
_CllaActiveTimeout_Object = MibScalar
cllaActiveTimeout = _CllaActiveTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1, 1),
    _CllaActiveTimeout_Type()
)
cllaActiveTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaActiveTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cllaActiveTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cllaActiveTimeout.setDescription("This object specifies timeout period for the Local EAP to remain active.")


class _CllaEapIdentityReqTimeout_Type(Unsigned32):
    """Custom type cllaEapIdentityReqTimeout based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CllaEapIdentityReqTimeout_Type.__name__ = "Unsigned32"
_CllaEapIdentityReqTimeout_Object = MibScalar
cllaEapIdentityReqTimeout = _CllaEapIdentityReqTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1, 2),
    _CllaEapIdentityReqTimeout_Type()
)
cllaEapIdentityReqTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapIdentityReqTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapIdentityReqTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cllaEapIdentityReqTimeout.setDescription("This object specifies timeout period for the EAP identity request, within which response should be sent.")


class _CllaEapIdentityReqMaxRetries_Type(Unsigned32):
    """Custom type cllaEapIdentityReqMaxRetries based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CllaEapIdentityReqMaxRetries_Type.__name__ = "Unsigned32"
_CllaEapIdentityReqMaxRetries_Object = MibScalar
cllaEapIdentityReqMaxRetries = _CllaEapIdentityReqMaxRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1, 3),
    _CllaEapIdentityReqMaxRetries_Type()
)
cllaEapIdentityReqMaxRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapIdentityReqMaxRetries.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapIdentityReqMaxRetries.setDescription("This object specifies maximum number of retransmissions for EAP Identity request.")


class _CllaEapDynamicWepKeyIndex_Type(Unsigned32):
    """Custom type cllaEapDynamicWepKeyIndex based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3),
    )


_CllaEapDynamicWepKeyIndex_Type.__name__ = "Unsigned32"
_CllaEapDynamicWepKeyIndex_Object = MibScalar
cllaEapDynamicWepKeyIndex = _CllaEapDynamicWepKeyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1, 4),
    _CllaEapDynamicWepKeyIndex_Type()
)
cllaEapDynamicWepKeyIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapDynamicWepKeyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapDynamicWepKeyIndex.setDescription("This object specifies key index for the EAP dynamic Wired Equivalent Privacy security policy. It applies to Static WEP key index of WLAN which has layer 2 security of type Static WEP. According to 802.11 standard 4 keys are supported for informing Mobile Station (clients) which key it should use for Static WEP Authentication The default value of 0 works for all devices, but for some old devices/clients which uses the unicast key as 3, the key index has to be configured to 3 to match the client side setting.")


class _CllaEapReqTimeout_Type(Unsigned32):
    """Custom type cllaEapReqTimeout based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CllaEapReqTimeout_Type.__name__ = "Unsigned32"
_CllaEapReqTimeout_Object = MibScalar
cllaEapReqTimeout = _CllaEapReqTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1, 5),
    _CllaEapReqTimeout_Type()
)
cllaEapReqTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapReqTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapReqTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cllaEapReqTimeout.setDescription("This object specifies timeout period for the EAP request , within which response should be sent.")


class _CllaEapReqMaxRetries_Type(Unsigned32):
    """Custom type cllaEapReqMaxRetries based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 20),
    )


_CllaEapReqMaxRetries_Type.__name__ = "Unsigned32"
_CllaEapReqMaxRetries_Object = MibScalar
cllaEapReqMaxRetries = _CllaEapReqMaxRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1, 6),
    _CllaEapReqMaxRetries_Type()
)
cllaEapReqMaxRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapReqMaxRetries.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapReqMaxRetries.setDescription("This object specifies maximum number of retransmissions for EAP request.")


class _CllaEapMaxLoginIgnIdResp_Type(TruthValue):
    """Custom type cllaEapMaxLoginIgnIdResp based on TruthValue"""
    defaultValue = 1


_CllaEapMaxLoginIgnIdResp_Type.__name__ = "TruthValue"
_CllaEapMaxLoginIgnIdResp_Object = MibScalar
cllaEapMaxLoginIgnIdResp = _CllaEapMaxLoginIgnIdResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1, 7),
    _CllaEapMaxLoginIgnIdResp_Type()
)
cllaEapMaxLoginIgnIdResp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapMaxLoginIgnIdResp.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapMaxLoginIgnIdResp.setDescription("This objects specifies whether the check to limit the number of devices that can be connected to the controller with the same username is enabled or not. You can login up to eight times from different devices (PDA, laptop, IP phone, and so on) on the same controller. A value of 'true' indicates it's enabled. A value of 'false' indicates it's disabled.")


class _CllaEapKeyTimeout_Type(Unsigned32):
    """Custom type cllaEapKeyTimeout based on Unsigned32"""
    defaultValue = 1000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(200, 5000),
    )


_CllaEapKeyTimeout_Type.__name__ = "Unsigned32"
_CllaEapKeyTimeout_Object = MibScalar
cllaEapKeyTimeout = _CllaEapKeyTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1, 8),
    _CllaEapKeyTimeout_Type()
)
cllaEapKeyTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapKeyTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapKeyTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cllaEapKeyTimeout.setDescription("This object specifies the amount of time in which the controller attempts to send an EAP key over the LAN to wireless clients using local EAP.")


class _CllaEapKeyMaxRetries_Type(Unsigned32):
    """Custom type cllaEapKeyMaxRetries based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4),
    )


_CllaEapKeyMaxRetries_Type.__name__ = "Unsigned32"
_CllaEapKeyMaxRetries_Object = MibScalar
cllaEapKeyMaxRetries = _CllaEapKeyMaxRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1, 9),
    _CllaEapKeyMaxRetries_Type()
)
cllaEapKeyMaxRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapKeyMaxRetries.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapKeyMaxRetries.setDescription("This object specifies the maximum number of times that the controller attempts to send an EAP key over the LAN to wireless clients using local EAP.")


class _CllaEapBroadcastKeyInterval_Type(Unsigned32):
    """Custom type cllaEapBroadcastKeyInterval based on Unsigned32"""
    defaultValue = 120

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(120, 86400),
    )


_CllaEapBroadcastKeyInterval_Type.__name__ = "Unsigned32"
_CllaEapBroadcastKeyInterval_Object = MibScalar
cllaEapBroadcastKeyInterval = _CllaEapBroadcastKeyInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 1, 10),
    _CllaEapBroadcastKeyInterval_Type()
)
cllaEapBroadcastKeyInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapBroadcastKeyInterval.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapBroadcastKeyInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cllaEapBroadcastKeyInterval.setDescription("This object specifies the amount of time in which the controller attempts to send an EAP key over the LAN to wireless clients using local EAP.")
_CllaEapProfileTable_Object = MibTable
cllaEapProfileTable = _CllaEapProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cllaEapProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileTable.setDescription("This table represents the local EAP authentication information on the controller. Rows are added or deleted by explicit management actions initiated by the user from a network management station through the cllaEapProfileRowStatus object.")
_CllaEapProfileEntry_Object = MibTableRow
cllaEapProfileEntry = _CllaEapProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2, 1)
)
cllaEapProfileEntry.setIndexNames(
    (0, "CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileName"),
)
if mibBuilder.loadTexts:
    cllaEapProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileEntry.setDescription("A conceptual row in cllaEapProfileTable. Each entry in this table represents the local EAP authentication information, identified by the cllEapProfileName.")


class _CllaEapProfileName_Type(DisplayString):
    """Custom type cllaEapProfileName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 63),
    )


_CllaEapProfileName_Type.__name__ = "DisplayString"
_CllaEapProfileName_Object = MibTableColumn
cllaEapProfileName = _CllaEapProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2, 1, 1),
    _CllaEapProfileName_Type()
)
cllaEapProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cllaEapProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileName.setDescription("This object represent the profile name used to identify the Local EAP information.")


class _CllaEapProfileMethods_Type(Bits):
    """Custom type cllaEapProfileMethods based on Bits"""
    namedValues = NamedValues(
        *(("none", 0),
          ("leap", 1),
          ("eapFast", 2),
          ("tls", 3),
          ("peap", 4))
    )

_CllaEapProfileMethods_Type.__name__ = "Bits"
_CllaEapProfileMethods_Object = MibTableColumn
cllaEapProfileMethods = _CllaEapProfileMethods_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2, 1, 2),
    _CllaEapProfileMethods_Type()
)
cllaEapProfileMethods.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cllaEapProfileMethods.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileMethods.setDescription("This object specifies the method type for this entry. none - No method is in use leap - LEAP is used as one of the methods eapFast - EAP-FAST is used as one of the methods tls - TLS is being used as one of the methods peap - PEAP is being used as one of the methods.")


class _CllaEapProfileCertIssuer_Type(Integer32):
    """Custom type cllaEapProfileCertIssuer based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("cisco", 1),
          ("vendor", 2))
    )


_CllaEapProfileCertIssuer_Type.__name__ = "Integer32"
_CllaEapProfileCertIssuer_Object = MibTableColumn
cllaEapProfileCertIssuer = _CllaEapProfileCertIssuer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2, 1, 3),
    _CllaEapProfileCertIssuer_Type()
)
cllaEapProfileCertIssuer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cllaEapProfileCertIssuer.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileCertIssuer.setDescription("This object specifies the name of the certificate issuer cisco - Cisco is the certificate issuer. vendor - The issuer is an outside vendor.")


class _CllaEapProfileCaCertificationCheck_Type(TruthValue):
    """Custom type cllaEapProfileCaCertificationCheck based on TruthValue"""
    defaultValue = 1


_CllaEapProfileCaCertificationCheck_Type.__name__ = "TruthValue"
_CllaEapProfileCaCertificationCheck_Object = MibTableColumn
cllaEapProfileCaCertificationCheck = _CllaEapProfileCaCertificationCheck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2, 1, 4),
    _CllaEapProfileCaCertificationCheck_Type()
)
cllaEapProfileCaCertificationCheck.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cllaEapProfileCaCertificationCheck.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileCaCertificationCheck.setDescription("This parameter specifies whether to check peer certificate against installed CA certificates. A value of 'true' indicates it's installed. A value of 'false' indicates it's not installed.")


class _CllaEapProfileCnCertificationIdVerify_Type(TruthValue):
    """Custom type cllaEapProfileCnCertificationIdVerify based on TruthValue"""
    defaultValue = 2


_CllaEapProfileCnCertificationIdVerify_Type.__name__ = "TruthValue"
_CllaEapProfileCnCertificationIdVerify_Object = MibTableColumn
cllaEapProfileCnCertificationIdVerify = _CllaEapProfileCnCertificationIdVerify_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2, 1, 5),
    _CllaEapProfileCnCertificationIdVerify_Type()
)
cllaEapProfileCnCertificationIdVerify.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cllaEapProfileCnCertificationIdVerify.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileCnCertificationIdVerify.setDescription("This parameter specifies whether to verify certificate CN against peer identity and user database.")


class _CllaEapProfileDateValidityEnabled_Type(TruthValue):
    """Custom type cllaEapProfileDateValidityEnabled based on TruthValue"""
    defaultValue = 1


_CllaEapProfileDateValidityEnabled_Type.__name__ = "TruthValue"
_CllaEapProfileDateValidityEnabled_Object = MibTableColumn
cllaEapProfileDateValidityEnabled = _CllaEapProfileDateValidityEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2, 1, 6),
    _CllaEapProfileDateValidityEnabled_Type()
)
cllaEapProfileDateValidityEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cllaEapProfileDateValidityEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileDateValidityEnabled.setDescription("This parameter specifies whether to verify certificate date is valid and is within validity period. A value of 'true' indicates it's valid. A value of 'false' indicates it's not valid.")


class _CllaEapProfileLocalCertificateRequired_Type(TruthValue):
    """Custom type cllaEapProfileLocalCertificateRequired based on TruthValue"""
    defaultValue = 2


_CllaEapProfileLocalCertificateRequired_Type.__name__ = "TruthValue"
_CllaEapProfileLocalCertificateRequired_Object = MibTableColumn
cllaEapProfileLocalCertificateRequired = _CllaEapProfileLocalCertificateRequired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2, 1, 7),
    _CllaEapProfileLocalCertificateRequired_Type()
)
cllaEapProfileLocalCertificateRequired.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cllaEapProfileLocalCertificateRequired.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileLocalCertificateRequired.setDescription("This object specifies cllaEapProfileMethods is EAP-FAST parameter. This parameter indicates whether local certificate is required.")


class _CllaEapProfileClientCertificateRequired_Type(TruthValue):
    """Custom type cllaEapProfileClientCertificateRequired based on TruthValue"""
    defaultValue = 2


_CllaEapProfileClientCertificateRequired_Type.__name__ = "TruthValue"
_CllaEapProfileClientCertificateRequired_Object = MibTableColumn
cllaEapProfileClientCertificateRequired = _CllaEapProfileClientCertificateRequired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2, 1, 8),
    _CllaEapProfileClientCertificateRequired_Type()
)
cllaEapProfileClientCertificateRequired.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cllaEapProfileClientCertificateRequired.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileClientCertificateRequired.setDescription("This object specifies cllaEapProfileMethods is EAP-FAST parameter. This parameter indicates whether client certificate is required.")
_CllaEapProfileRowStatus_Type = RowStatus
_CllaEapProfileRowStatus_Object = MibTableColumn
cllaEapProfileRowStatus = _CllaEapProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 2, 1, 9),
    _CllaEapProfileRowStatus_Type()
)
cllaEapProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cllaEapProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapProfileRowStatus.setDescription("This object specifies to add or delete an entry in this table.")
_CllaWlanProfileTable_Object = MibTable
cllaWlanProfileTable = _CllaWlanProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cllaWlanProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cllaWlanProfileTable.setDescription("This table represents the information about configuring the EAP profiles for a WLAN. The creation of a new row occurs when a WLAN entry is added through an explicit network management action to the cLWlanConfigTable in CISCO-LWAPP-WLAN-MIB. Similarly, deletion of a row in cLWlanConfigTable through user action, causes the deletion of corresponding row in this table.")
_CllaWlanProfileEntry_Object = MibTableRow
cllaWlanProfileEntry = _CllaWlanProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 3, 1)
)
cllaWlanProfileEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    cllaWlanProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cllaWlanProfileEntry.setDescription("Each entry in this table provides information about the Local EAP profile configured for this WLAN.")


class _CllaWlanProfileName_Type(DisplayString):
    """Custom type cllaWlanProfileName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 63),
    )


_CllaWlanProfileName_Type.__name__ = "DisplayString"
_CllaWlanProfileName_Object = MibTableColumn
cllaWlanProfileName = _CllaWlanProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 3, 1, 1),
    _CllaWlanProfileName_Type()
)
cllaWlanProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaWlanProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cllaWlanProfileName.setDescription("This object specifies the profile name configured for this WLAN.")
_CllaWlanProfileState_Type = TruthValue
_CllaWlanProfileState_Object = MibTableColumn
cllaWlanProfileState = _CllaWlanProfileState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 3, 1, 2),
    _CllaWlanProfileState_Type()
)
cllaWlanProfileState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaWlanProfileState.setStatus("current")
if mibBuilder.loadTexts:
    cllaWlanProfileState.setDescription("This object specifies whether Local Authentication is enabled or disabled for this WLAN.")
_CllaUserPriorityTable_Object = MibTable
cllaUserPriorityTable = _CllaUserPriorityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cllaUserPriorityTable.setStatus("current")
if mibBuilder.loadTexts:
    cllaUserPriorityTable.setDescription("This table contains entries for 802.11 user credential methods configured in the controller. At startup, all the entries in this table are set up by the central controller. A management application can later change the priority order using the cllaUserPriorityNumber.")
_CllaUserPriorityEntry_Object = MibTableRow
cllaUserPriorityEntry = _CllaUserPriorityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 4, 1)
)
cllaUserPriorityEntry.setIndexNames(
    (0, "CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaUserCredential"),
)
if mibBuilder.loadTexts:
    cllaUserPriorityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cllaUserPriorityEntry.setDescription("A conceptual row in cllaUserPriorityTable. There is an entry in this table for each 802.11 user authentication available at the agent, as identified by a value of cllaUserCredential.")


class _CllaUserCredential_Type(Integer32):
    """Custom type cllaUserCredential based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("local", 1),
          ("ldap", 2))
    )


_CllaUserCredential_Type.__name__ = "Integer32"
_CllaUserCredential_Object = MibTableColumn
cllaUserCredential = _CllaUserCredential_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 4, 1, 1),
    _CllaUserCredential_Type()
)
cllaUserCredential.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cllaUserCredential.setStatus("current")
if mibBuilder.loadTexts:
    cllaUserCredential.setDescription("This object represents the user crediantial information. local - indicates that local credential is used for authentication ldap - indicates that LDAP credential is used for authentication.")


class _CllaUserPriorityNumber_Type(Integer32):
    """Custom type cllaUserPriorityNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2),
    )


_CllaUserPriorityNumber_Type.__name__ = "Integer32"
_CllaUserPriorityNumber_Object = MibTableColumn
cllaUserPriorityNumber = _CllaUserPriorityNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 4, 1, 2),
    _CllaUserPriorityNumber_Type()
)
cllaUserPriorityNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaUserPriorityNumber.setStatus("current")
if mibBuilder.loadTexts:
    cllaUserPriorityNumber.setDescription("This object specifies the order in which the user credentials are validated by the controller. At start up, the agent assigns the value of this object. Later this can be changed by the management station. This object reflects the priority in which the user credential information is applied. A lower value indicates an higher priority. For example, an entry set to value '1' has a higher priority over an entry set to value '2'. The zero value indicates that the priority is not set. No two instances of this object will have the same priority.")
_CllaEapParams_ObjectIdentity = ObjectIdentity
cllaEapParams = _CllaEapParams_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 5)
)


class _CllaEapMethodPacTtl_Type(Unsigned32):
    """Custom type cllaEapMethodPacTtl based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CllaEapMethodPacTtl_Type.__name__ = "Unsigned32"
_CllaEapMethodPacTtl_Object = MibScalar
cllaEapMethodPacTtl = _CllaEapMethodPacTtl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 5, 1),
    _CllaEapMethodPacTtl_Type()
)
cllaEapMethodPacTtl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapMethodPacTtl.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapMethodPacTtl.setUnits("days")
if mibBuilder.loadTexts:
    cllaEapMethodPacTtl.setDescription("This object specifies EAP Fast parameter. This parameter represents time to live for the protected access credentials.")


class _CllaEapAnonymousProvEnabled_Type(TruthValue):
    """Custom type cllaEapAnonymousProvEnabled based on TruthValue"""
    defaultValue = 1


_CllaEapAnonymousProvEnabled_Type.__name__ = "TruthValue"
_CllaEapAnonymousProvEnabled_Object = MibScalar
cllaEapAnonymousProvEnabled = _CllaEapAnonymousProvEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 5, 2),
    _CllaEapAnonymousProvEnabled_Type()
)
cllaEapAnonymousProvEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapAnonymousProvEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapAnonymousProvEnabled.setDescription("This object specifies EAP Fast parameter. This parameter represents whether anonymous provisioning is enabled. A value of 'true' indicates the controller will accept anonymous requests. A value of 'false' indicates that the controller will reject anonymous requests.")


class _CllaEapAuthorityId_Type(OctetString):
    """Custom type cllaEapAuthorityId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CllaEapAuthorityId_Type.__name__ = "OctetString"
_CllaEapAuthorityId_Object = MibScalar
cllaEapAuthorityId = _CllaEapAuthorityId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 5, 3),
    _CllaEapAuthorityId_Type()
)
cllaEapAuthorityId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapAuthorityId.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapAuthorityId.setDescription("This object specifies EAP Fast parameter. This parameter configures the authority ID. The maximum length per platform is specified by the cllaEapAuthorityIdLength object.")


class _CllaEapAuthorityInfo_Type(OctetString):
    """Custom type cllaEapAuthorityInfo based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CllaEapAuthorityInfo_Type.__name__ = "OctetString"
_CllaEapAuthorityInfo_Object = MibScalar
cllaEapAuthorityInfo = _CllaEapAuthorityInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 5, 4),
    _CllaEapAuthorityInfo_Type()
)
cllaEapAuthorityInfo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapAuthorityInfo.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapAuthorityInfo.setDescription("This object specifies EAP Fast parameter. This parameter configures the authority information.")


class _CllaEapServerKey_Type(OctetString):
    """Custom type cllaEapServerKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CllaEapServerKey_Type.__name__ = "OctetString"
_CllaEapServerKey_Object = MibScalar
cllaEapServerKey = _CllaEapServerKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 5, 5),
    _CllaEapServerKey_Type()
)
cllaEapServerKey.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllaEapServerKey.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapServerKey.setDescription("This object specifies EAP Fast parameter. This parameter configures the server key ID.")


class _CllaEapAuthorityIdLength_Type(Unsigned32):
    """Custom type cllaEapAuthorityIdLength based on Unsigned32"""
    defaultValue = 32

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_CllaEapAuthorityIdLength_Type.__name__ = "Unsigned32"
_CllaEapAuthorityIdLength_Object = MibScalar
cllaEapAuthorityIdLength = _CllaEapAuthorityIdLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 1, 1, 5, 6),
    _CllaEapAuthorityIdLength_Type()
)
cllaEapAuthorityIdLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cllaEapAuthorityIdLength.setStatus("current")
if mibBuilder.loadTexts:
    cllaEapAuthorityIdLength.setDescription("This object indicates the length of the cllaEapAuthorityId object, supported by this agent implementation.")
_CiscoLwappLocalAuthMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappLocalAuthMIBConform = _CiscoLwappLocalAuthMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 2)
)
_CiscoLwappLocalAuthMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappLocalAuthMIBCompliances = _CiscoLwappLocalAuthMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 2, 1)
)
_CiscoLwappLocalAuthMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappLocalAuthMIBGroups = _CiscoLwappLocalAuthMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 2, 2)
)

# Managed Objects groups

ciscoLwappLocalAuthMIBConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 2, 2, 1)
)
ciscoLwappLocalAuthMIBConfigGroup.setObjects(
      *(("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaActiveTimeout"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileMethods"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileCertIssuer"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileCaCertificationCheck"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileCnCertificationIdVerify"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileDateValidityEnabled"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileLocalCertificateRequired"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileClientCertificateRequired"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileRowStatus"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaWlanProfileName"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaWlanProfileState"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaUserPriorityNumber"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapMethodPacTtl"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapAnonymousProvEnabled"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapAuthorityId"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapAuthorityInfo"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapServerKey"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapAuthorityIdLength"))
)
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIBConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIBConfigGroup.setDescription("This collection of objects specifies the required configuration parameters for local authentication. ciscoLwappLocalAuthMIBConfigGroup object is superseded by ciscoLwappLocalAuthMIBConfigGroupSup1.")

ciscoLwappLocalAuthMIBConfigGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 2, 2, 2)
)
ciscoLwappLocalAuthMIBConfigGroupSup1.setObjects(
      *(("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaActiveTimeout"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapIdentityReqTimeout"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapIdentityReqMaxRetries"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapDynamicWepKeyIndex"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapReqTimeout"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapReqMaxRetries"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileMethods"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileCertIssuer"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileCaCertificationCheck"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileCnCertificationIdVerify"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileDateValidityEnabled"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileLocalCertificateRequired"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileClientCertificateRequired"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapProfileRowStatus"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaWlanProfileName"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaWlanProfileState"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaUserPriorityNumber"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapMethodPacTtl"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapAnonymousProvEnabled"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapAuthorityId"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapAuthorityInfo"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapServerKey"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapAuthorityIdLength"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapMaxLoginIgnIdResp"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapKeyTimeout"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapKeyMaxRetries"),
        ("CISCO-LWAPP-LOCAL-AUTH-MIB", "cllaEapBroadcastKeyInterval"))
)
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIBConfigGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIBConfigGroupSup1.setDescription("This collection of objects specifies the required configuration parameters for local authentication.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappLocalAuthMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 2, 1, 1)
)
ciscoLwappLocalAuthMIBCompliance.setObjects(
    ("CISCO-LWAPP-LOCAL-AUTH-MIB", "ciscoLwappLocalAuthMIBConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappLocalAuthMIB module.")

ciscoLwappLocalAuthMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 619, 2, 1, 2)
)
ciscoLwappLocalAuthMIBComplianceRev1.setObjects(
    ("CISCO-LWAPP-LOCAL-AUTH-MIB", "ciscoLwappLocalAuthMIBConfigGroupSup1")
)
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappLocalAuthMIBComplianceRev1.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappLocalAuthMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-LOCAL-AUTH-MIB",
    **{"ciscoLwappLocalAuthMIB": ciscoLwappLocalAuthMIB,
       "ciscoLwappLocalAuthMIBNotifs": ciscoLwappLocalAuthMIBNotifs,
       "ciscoLwappLocalAuthMIBObjects": ciscoLwappLocalAuthMIBObjects,
       "cllaConfig": cllaConfig,
       "cllaLocalAuth": cllaLocalAuth,
       "cllaActiveTimeout": cllaActiveTimeout,
       "cllaEapIdentityReqTimeout": cllaEapIdentityReqTimeout,
       "cllaEapIdentityReqMaxRetries": cllaEapIdentityReqMaxRetries,
       "cllaEapDynamicWepKeyIndex": cllaEapDynamicWepKeyIndex,
       "cllaEapReqTimeout": cllaEapReqTimeout,
       "cllaEapReqMaxRetries": cllaEapReqMaxRetries,
       "cllaEapMaxLoginIgnIdResp": cllaEapMaxLoginIgnIdResp,
       "cllaEapKeyTimeout": cllaEapKeyTimeout,
       "cllaEapKeyMaxRetries": cllaEapKeyMaxRetries,
       "cllaEapBroadcastKeyInterval": cllaEapBroadcastKeyInterval,
       "cllaEapProfileTable": cllaEapProfileTable,
       "cllaEapProfileEntry": cllaEapProfileEntry,
       "cllaEapProfileName": cllaEapProfileName,
       "cllaEapProfileMethods": cllaEapProfileMethods,
       "cllaEapProfileCertIssuer": cllaEapProfileCertIssuer,
       "cllaEapProfileCaCertificationCheck": cllaEapProfileCaCertificationCheck,
       "cllaEapProfileCnCertificationIdVerify": cllaEapProfileCnCertificationIdVerify,
       "cllaEapProfileDateValidityEnabled": cllaEapProfileDateValidityEnabled,
       "cllaEapProfileLocalCertificateRequired": cllaEapProfileLocalCertificateRequired,
       "cllaEapProfileClientCertificateRequired": cllaEapProfileClientCertificateRequired,
       "cllaEapProfileRowStatus": cllaEapProfileRowStatus,
       "cllaWlanProfileTable": cllaWlanProfileTable,
       "cllaWlanProfileEntry": cllaWlanProfileEntry,
       "cllaWlanProfileName": cllaWlanProfileName,
       "cllaWlanProfileState": cllaWlanProfileState,
       "cllaUserPriorityTable": cllaUserPriorityTable,
       "cllaUserPriorityEntry": cllaUserPriorityEntry,
       "cllaUserCredential": cllaUserCredential,
       "cllaUserPriorityNumber": cllaUserPriorityNumber,
       "cllaEapParams": cllaEapParams,
       "cllaEapMethodPacTtl": cllaEapMethodPacTtl,
       "cllaEapAnonymousProvEnabled": cllaEapAnonymousProvEnabled,
       "cllaEapAuthorityId": cllaEapAuthorityId,
       "cllaEapAuthorityInfo": cllaEapAuthorityInfo,
       "cllaEapServerKey": cllaEapServerKey,
       "cllaEapAuthorityIdLength": cllaEapAuthorityIdLength,
       "ciscoLwappLocalAuthMIBConform": ciscoLwappLocalAuthMIBConform,
       "ciscoLwappLocalAuthMIBCompliances": ciscoLwappLocalAuthMIBCompliances,
       "ciscoLwappLocalAuthMIBCompliance": ciscoLwappLocalAuthMIBCompliance,
       "ciscoLwappLocalAuthMIBComplianceRev1": ciscoLwappLocalAuthMIBComplianceRev1,
       "ciscoLwappLocalAuthMIBGroups": ciscoLwappLocalAuthMIBGroups,
       "ciscoLwappLocalAuthMIBConfigGroup": ciscoLwappLocalAuthMIBConfigGroup,
       "ciscoLwappLocalAuthMIBConfigGroupSup1": ciscoLwappLocalAuthMIBConfigGroupSup1}
)
