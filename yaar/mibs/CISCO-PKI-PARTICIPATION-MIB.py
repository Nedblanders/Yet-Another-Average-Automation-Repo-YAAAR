# SNMP MIB module (CISCO-PKI-PARTICIPATION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PKI-PARTICIPATION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:56:24 2026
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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

cpkiMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 505)
)
if mibBuilder.loadTexts:
    cpkiMIB.setRevisions(
        ("2005-10-22 00:00",)
    )
if mibBuilder.loadTexts:
    cpkiMIB.setLastUpdated("200510220000Z")
if mibBuilder.loadTexts:
    cpkiMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cpkiMIB.setContactInfo(" Cisco Systems Network Management Technology Group Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    cpkiMIB.setDescription("A networking device may provide several security services and protocols like SSL, SSH, IPSec/IKE etc. which need identities in the form of X509 certificates. The device uses these certificates (called identity certificates) to authenticate itself to various clients communicating with the device using these protocols and also to provide other protection for the communication like confidentiality, integrity and non-repudiation. In addition, the device may need to authenticate the clients which involves, among other things, verifying the certificates presented by the clients (peer certificates) during the protocol exchanges. The certificate verification, in turn, involves the certificate revocation status checking and the certificate signature verification. This MIB applies to the public key infrastructure (PKI) participation feature which enables a networking device to participate in one or more PKI services (also called Certificate Authorities) enabling it to obtain one or more X509 identity certificates for its own use as well as to verify peer certificates. This MIB organizes the various certificates, key-pairs and Certificate Authority related information into the tables: the trustpoint table for certificate and CA information and a key-pair table for the key-pair information for each type of key-pair such as RSA, DSA etc. An entry in the trustpoint table corresponds to a trusted CA for obtaining an identity certificate from and also for verifying the peer certificates issued by that CA. The entry contains information about the CA certificate, the identity certificate - if obtained - from the CA, the corresponding key-pair from a key-pair table (for which the identity certificate was obtained) and the information needed for revocation checking of certitifates issued by the CA. For each type (RSA, DSA etc.) of key-pair supported by the device, a key-pair table is present and contains an entry for each key-pair of that type present in the device. This allows future expansion of the MIB to support additional key-pair types (currently only RSA key-pair is supported). As seen above, a key-pair entry from a key-pair table can be associated to an entry in the trustpoint table. A key- pair entry can be associated to multiple trustpoint table entries but not vice versa. This MIB supports the certificate work-flow operations, generally used for generating the key-pairs and obtaining the certificates for them from various CAs. The following are the steps in one typical work-flow: 1. create a trustpoint (an entry in trustpoint table) in the device. 2. Authenticate a CA (this involves manually verifying the CA certificate/chain fingerprints and then inputing the CA certificate/chain into the trustpoint). 3. Generate a key-pair (an entry in key-pair table). 4. Associate the key-pair to the trustpoint. 5. Generate a pkcs#10 Certificate Signing Request (CSR) in the trustpoint. 7. Submit CSR to the CA and get the identity certificate. 9. Input the identity certificate into the trustpoint. In another typical certificate work-flow, the key-pair and the corresponding identity certificate are allowed to be generated/obtained outside the device by whatever means and then input to the device in the pkcs#12 form. This MIB does not support the configuration of individual security services like SSL, SSH, IPsec/IKE etc. to use particular trustpoints or certificates and key-pairs in them. Instead the security services certificate usage configuration is supported in the respective feature MIBs. Glossary of the terms used in this MIB: -------------------------------------- key-pair - A pair of public-key cryptographic keys in which one is public and the other private. RSA key-pair - A key-pair belonging to the RSA public-key cryptography algorithm. Certificate Authority (CA) - A service which issues X509 certificates to certify the identity (name) and public-key of end entities. X509 - A standard for certificates and CRLs. Reference: RFC 2459. CA certificate - The self-signed certificate of a CA certifying its own identity and public-key. CA certificate chain - If a CA is certified by another CA which, in turn, was certified by a third CA and so on, ending in a CA which is self-certified, the original CA is said to be a subordinate CA and its CA certificate is a chain which is the set of CA certificates of all CAs involved. Identity certificate - The certificate of a device issued by a CA in which the device identity and public-key are certified. Trustpoint - The various information about a CA (including its CA certificate/chain), which the device wants to trust so that it can use it to enroll with the CA to g et an identity certificate and/or use it to verify the peer certificates issed by the CA. Certificate fingerptint - The digest of a certificate computed using MD5 or SHA hash algorithm. CA authentication - The process of configuring the CA certificate/chain for a trustpoint. The process involves calculating the fingerprints of the CA certificates and verifying them against the same already published by the CAs. Enrollment - The process of creating a Certificate Signing Request in a trustpoint, submitting it to corresponding CA, getting back the identity certificate and inputing it into the trustpoint. Certificate verification - The process of verifying the signature on a certificate to see if it was really signed by the CA who issued it. This verification process uses the CA certificate/chain. The certificate verification also involves verifying the validity of certificate with respect to current time by checking against the validity interval given in the certificate and the revocation status of the certificate as maintained by the CA. Certificate Signing Request (CSR) - A request to a CA for signing a certificate of an entity. The request contains the public key, the name and other attributes of the entity. pkcs#10 - A standard syntax for the CSR, Reference: RFC 2986. pkcs#12 - A standard for exporting and importing a certificate along with associated key-pair and CA certificate/chain. Reference: PKCS #12 v1.0: Personal Information Exchange Syntax Standard, RSA Laboratories, June 24, 1999 CRL - Certificate Revocation List, a list of certificates that are revoked, as maintained by a CA. OCSP - Online Certificate Staus Protocol, a protocol for online checking of the revocation status of certificates. PEM format - A printable text encoding format for certificates, key-pairs and CRLs, as employed by the Privacy Enhanced Mail standard. Reference: RFCs 1421-1424. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoPkiAction(TextualConvention, Integer32):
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
        *(("noop", 1),
          ("caauth", 2),
          ("cadelete", 3),
          ("certreq", 4),
          ("certimport", 5),
          ("certdelete", 6),
          ("pkcs12import", 7),
          ("pkcs12export", 8),
          ("certconfirm", 9),
          ("certnoconfirm", 10),
          ("forcecertdelete", 11),
          ("crlimport", 12),
          ("crldelete", 13))
    )

    if mibBuilder.loadTexts:
        description = "The PKI Support Actions for performing the certificate work-flow operations. 'noop' - No operation 'caauth' - Certificate Authority (CA) authentication. This operation is provided to authenticate a CA and install its CA certificate/chain in a trustpoint This action needs to be followed up with the 'certconfirm' or 'certnoconfirm' action explained below. 'cadelete' - CA Certificate/chain deletion. This operation is provided to delete the CA certificate/chain from a trustpoint. 'certreq' - Identity certificate Request creation. This operation is provided to generate a pkcs#10 format certificate request needed to obtain an identity certificate from a CA. 'certimport' - Identity certificate import. This operation is provided to install an identity certificate obtained from a CA for an earlier certificate request, in a trustpoint. 'certdelete' - Identity certificate deletion. This operation is provided to delete the identity certificate from a trustpoint. If the certificate is the only generic certificate in the device, delete is not allowed; 'forcecertdelete' operation needs to be used to force the delete. 'pkcs12import' - This operation is provided to facilitate the importing of the identity certificate, corresponding key-pair and CA certificate/chain in pkcs#12 format into a trustpoint. 'pkcs12export' - This operation is provided to facilitate the exporting of the key-pair, identity certificate and the CA certificate in pkcs#12format from a trustpoint. 'certconfirm' - This operation is provided to confirm the acceptability of a certificate after manual verification of its fingerprint subsequent to the action 'caauth', there by completing that action and installing the certificate in the trustpoint. 'certnoconfirm' - This operation is provided to confirm the unacceptability of a certificate after the manual verification of its fingerprint subsequent to the action 'caauth', there by rejecting the certificate and completing that action. 'forcecertdelete' - Same as 'certdelete' except it forces the delete. 'crlimport' - CRL import. This operation is provided to import a CRL into a trustpoint. 'crldelete' - CRL delete. This operation is provided to delete the CRL from a trustpoint. "


class CiscoPkiActionResult(TextualConvention, Integer32):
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
        *(("none", 1),
          ("success", 2),
          ("failed", 3),
          ("inProgress", 4),
          ("needConfirm", 5))
    )

    if mibBuilder.loadTexts:
        description = "Result of the PKI Support action performed. An instance of this TC corresponds to an instance of the TC CpkiAction. 'none' - No action was performed yet. 'success' - Execution of the action triggered is completed successfully. 'failed' - Execution of the action triggered has failed. 'inProgress' - Execution of the action triggered is in progress. 'needConfirm' - Further continuation of execution of the action triggered requires confirmation from the user. "


# MIB Managed Objects in the order of their OIDs

_CpkiMIBNotifs_ObjectIdentity = ObjectIdentity
cpkiMIBNotifs = _CpkiMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 0)
)
_CpkiMIBObjects_ObjectIdentity = ObjectIdentity
cpkiMIBObjects = _CpkiMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1)
)
_CpkiConfig_ObjectIdentity = ObjectIdentity
cpkiConfig = _CpkiConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1)
)
_CpkiRSAKeyPairTable_Object = MibTable
cpkiRSAKeyPairTable = _CpkiRSAKeyPairTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cpkiRSAKeyPairTable.setStatus("current")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairTable.setDescription("A list of RSA key-pair entries.")
_CpkiRSAKeyPairEntry_Object = MibTableRow
cpkiRSAKeyPairEntry = _CpkiRSAKeyPairEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 1, 1)
)
cpkiRSAKeyPairEntry.setIndexNames(
    (0, "CISCO-PKI-PARTICIPATION-MIB", "cpkiRSAKeyPairName"),
)
if mibBuilder.loadTexts:
    cpkiRSAKeyPairEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairEntry.setDescription("The RSA key-pair entry. The entry specifies the key-pair name, size, whether it is exportable and the filename where the key-pair is stored. Each entry corresponds to a RSA key-pair generated internally in the device or imported from outside. When a new entry is created, a new RSA key-pair is generated in the device and stored in a corresponding file. When an entry is deleted through row deletion, the corresponding key-pair is destroyed. The entry is not allowed to be modified after creation as a key-pair is not modifiable after its generation. ")


class _CpkiRSAKeyPairName_Type(SnmpAdminString):
    """Custom type cpkiRSAKeyPairName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CpkiRSAKeyPairName_Type.__name__ = "SnmpAdminString"
_CpkiRSAKeyPairName_Object = MibTableColumn
cpkiRSAKeyPairName = _CpkiRSAKeyPairName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 1, 1, 1),
    _CpkiRSAKeyPairName_Type()
)
cpkiRSAKeyPairName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairName.setStatus("current")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairName.setDescription("The unique name or label of key-pair.")
_CpkiRSAKeyPairId_Type = Unsigned32
_CpkiRSAKeyPairId_Object = MibTableColumn
cpkiRSAKeyPairId = _CpkiRSAKeyPairId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 1, 1, 2),
    _CpkiRSAKeyPairId_Type()
)
cpkiRSAKeyPairId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairId.setStatus("current")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairId.setDescription("A unique identification nubmer of the RSA key-pair. This is included to support ordered lists of RSA key-pairs when needed. One such scenario where such ordered list may be needed is for per application configuration of key-pairs.")


class _CpkiRSAKeyPairSize_Type(Integer32):
    """Custom type cpkiRSAKeyPairSize based on Integer32"""
    defaultValue = 1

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
        *(("rsa512", 1),
          ("rsa768", 2),
          ("rsa1024", 3),
          ("rsa1536", 4),
          ("rsa2048", 5))
    )


_CpkiRSAKeyPairSize_Type.__name__ = "Integer32"
_CpkiRSAKeyPairSize_Object = MibTableColumn
cpkiRSAKeyPairSize = _CpkiRSAKeyPairSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 1, 1, 3),
    _CpkiRSAKeyPairSize_Type()
)
cpkiRSAKeyPairSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairSize.setStatus("current")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairSize.setDescription("The size of the key. The following modulus sizes are defined: 512-bit, 768-bit, 1024-bit, 1536-bit and 2048-bit. Once created, the size cannot be changed. After key-pair has been deleted through row deletion, the entry can be created again with another size. ")


class _CpkiRSAPvtKeyFileName_Type(SnmpAdminString):
    """Custom type cpkiRSAPvtKeyFileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpkiRSAPvtKeyFileName_Type.__name__ = "SnmpAdminString"
_CpkiRSAPvtKeyFileName_Object = MibTableColumn
cpkiRSAPvtKeyFileName = _CpkiRSAPvtKeyFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 1, 1, 4),
    _CpkiRSAPvtKeyFileName_Type()
)
cpkiRSAPvtKeyFileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiRSAPvtKeyFileName.setStatus("current")
if mibBuilder.loadTexts:
    cpkiRSAPvtKeyFileName.setDescription("The name of the file storing the RSA private key. This filename is automatically generated from the key-pair name. It is a unix style '/' seperated string representing the absolute path of the file in the file system of the device")


class _CpkiRSAKeyPairExportable_Type(TruthValue):
    """Custom type cpkiRSAKeyPairExportable based on TruthValue"""
    defaultValue = 1


_CpkiRSAKeyPairExportable_Type.__name__ = "TruthValue"
_CpkiRSAKeyPairExportable_Object = MibTableColumn
cpkiRSAKeyPairExportable = _CpkiRSAKeyPairExportable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 1, 1, 5),
    _CpkiRSAKeyPairExportable_Type()
)
cpkiRSAKeyPairExportable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairExportable.setStatus("current")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairExportable.setDescription("The key-pair is exportable through the 'exportpkcs12' PKI support action. Once created, the exportable flag value cannot be changed. After key-pair has been deleted through row deletion, the entry can be created again with another value for the exportable flag")


class _CpkiRSAKeyPairStorageType_Type(StorageType):
    """Custom type cpkiRSAKeyPairStorageType based on StorageType"""
    defaultValue = 3


_CpkiRSAKeyPairStorageType_Type.__name__ = "StorageType"
_CpkiRSAKeyPairStorageType_Object = MibTableColumn
cpkiRSAKeyPairStorageType = _CpkiRSAKeyPairStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 1, 1, 6),
    _CpkiRSAKeyPairStorageType_Type()
)
cpkiRSAKeyPairStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairStorageType.setDescription("The storage type for this conceptual row.")
_CpkiRSAKeyPairConfigRowStatus_Type = RowStatus
_CpkiRSAKeyPairConfigRowStatus_Object = MibTableColumn
cpkiRSAKeyPairConfigRowStatus = _CpkiRSAKeyPairConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 1, 1, 7),
    _CpkiRSAKeyPairConfigRowStatus_Type()
)
cpkiRSAKeyPairConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpkiRSAKeyPairConfigRowStatus.setDescription("The conceptual row status of the key-pair entry. Deleting an entry through row delete will fail if the entry is being pointed to from an instance from cpkiTrustPointTable. The objects in the entry may not be modified while the value of this object is active(1). An attempt to set these objects while the value of cpkiRSAKeyPairConfigRowStatus is active(1) will result in an inconsistentValue error.")
_CpkiTrustPointTable_Object = MibTable
cpkiTrustPointTable = _CpkiTrustPointTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cpkiTrustPointTable.setStatus("current")
if mibBuilder.loadTexts:
    cpkiTrustPointTable.setDescription("A list of trustpoint, associated key-pair, certificates and revocation checking configuration entries. The table also provides control, actions, current operating state information and last action result information for the certificate work-flow if being carried out using the PKI support actions.")
_CpkiTrustPointEntry_Object = MibTableRow
cpkiTrustPointEntry = _CpkiTrustPointEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1)
)
cpkiTrustPointEntry.setIndexNames(
    (0, "CISCO-PKI-PARTICIPATION-MIB", "cpkiTrustPointName"),
)
if mibBuilder.loadTexts:
    cpkiTrustPointEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpkiTrustPointEntry.setDescription("The trustpoint configuration entry. This entry specifies the trustpoint name, the associated key-pair index, the identity certificate filename, some important attributes in the identity certificate and the issuer (CA) certificate filename and important attributes in the issuer certificate. The entry also specifies the certificate revocation checking methods and OCSP URL configuration. ")


class _CpkiTrustPointName_Type(SnmpAdminString):
    """Custom type cpkiTrustPointName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CpkiTrustPointName_Type.__name__ = "SnmpAdminString"
_CpkiTrustPointName_Object = MibTableColumn
cpkiTrustPointName = _CpkiTrustPointName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 1),
    _CpkiTrustPointName_Type()
)
cpkiTrustPointName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpkiTrustPointName.setStatus("current")
if mibBuilder.loadTexts:
    cpkiTrustPointName.setDescription("The unique name or label of a trustpoint.")
_CpkiTrustPointId_Type = Unsigned32
_CpkiTrustPointId_Object = MibTableColumn
cpkiTrustPointId = _CpkiTrustPointId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 2),
    _CpkiTrustPointId_Type()
)
cpkiTrustPointId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiTrustPointId.setStatus("current")
if mibBuilder.loadTexts:
    cpkiTrustPointId.setDescription("A unique identification number of the trustpoint. This is included to support ordered lists of trustpoints when needed. One such scenario where such ordered list may be needed is for per application configuration of trustpoints for certificate selection")


class _CpkiKeyPairName_Type(SnmpAdminString):
    """Custom type cpkiKeyPairName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CpkiKeyPairName_Type.__name__ = "SnmpAdminString"
_CpkiKeyPairName_Object = MibTableColumn
cpkiKeyPairName = _CpkiKeyPairName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 3),
    _CpkiKeyPairName_Type()
)
cpkiKeyPairName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiKeyPairName.setStatus("current")
if mibBuilder.loadTexts:
    cpkiKeyPairName.setDescription("The name of the associated key-pair from a key-pair table. If a key-pair is not yet associated, the value of this object will be a zero length string. If a key-pair is already associated, it can be modified only if the identity certificate is absent as indicated by a non-zero length string value of the object cpkiIssuerCertFileName. This is because of the fact that the identity certificate is certifying this key-pair.")


class _CpkiIdCertFileName_Type(SnmpAdminString):
    """Custom type cpkiIdCertFileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpkiIdCertFileName_Type.__name__ = "SnmpAdminString"
_CpkiIdCertFileName_Object = MibTableColumn
cpkiIdCertFileName = _CpkiIdCertFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 4),
    _CpkiIdCertFileName_Type()
)
cpkiIdCertFileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIdCertFileName.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIdCertFileName.setDescription("The name of the file storing the identity certificate. It is a unix style '/' seperated string representing the absolute path of the file in the file system of the device. If there is no identity certificate obtained as yet, the value of this object will be a zero length string. This object gets its non-zero length string value after a successful 'certimport' or 'pkcs12import' PKI support action triggered on the object cpkiAction. This object gets set to zero length string when the identity certificate is deleted through a successful 'certdelete' action triggered on the object cpkiAction.")


class _CpkiIdCertSubjectName_Type(SnmpAdminString):
    """Custom type cpkiIdCertSubjectName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpkiIdCertSubjectName_Type.__name__ = "SnmpAdminString"
_CpkiIdCertSubjectName_Object = MibTableColumn
cpkiIdCertSubjectName = _CpkiIdCertSubjectName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 5),
    _CpkiIdCertSubjectName_Type()
)
cpkiIdCertSubjectName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIdCertSubjectName.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIdCertSubjectName.setReference("RFC 2459, Internet X.509 Public Key Infrastructure Certificate and CRL Profile, Section 4.1.2.6")
if mibBuilder.loadTexts:
    cpkiIdCertSubjectName.setDescription("The subject name of the identity certificate. If there is no certificate (as indicated by a zero length string value of the object cpkiIdCertFileName) or no subject name in the certificate, the value of this object will be a zero length string.")


class _CpkiIdCertSerialNum_Type(SnmpAdminString):
    """Custom type cpkiIdCertSerialNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpkiIdCertSerialNum_Type.__name__ = "SnmpAdminString"
_CpkiIdCertSerialNum_Object = MibTableColumn
cpkiIdCertSerialNum = _CpkiIdCertSerialNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 6),
    _CpkiIdCertSerialNum_Type()
)
cpkiIdCertSerialNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIdCertSerialNum.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIdCertSerialNum.setReference("RFC 2459, Internet X.509 Public Key Infrastructure Certificate and CRL Profile, Section 4.1.2.2")
if mibBuilder.loadTexts:
    cpkiIdCertSerialNum.setDescription("The serial number of the identity certificate. If there is no certificate (as indicated by a zero length string value of the object cpkiIdCertFileName), the value of this object will be a zero length string.")
_CpkiIdCertStartDate_Type = DateAndTime
_CpkiIdCertStartDate_Object = MibTableColumn
cpkiIdCertStartDate = _CpkiIdCertStartDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 7),
    _CpkiIdCertStartDate_Type()
)
cpkiIdCertStartDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIdCertStartDate.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIdCertStartDate.setReference("RFC 2459, Internet X.509 Public Key Infrastructure Certificate and CRL Profile, Section 4.1.2.5")
if mibBuilder.loadTexts:
    cpkiIdCertStartDate.setDescription("The time when the identity certificate starts to be valid, corresponding to the notBefore field in the certificate. If there is no certificate (as indicated by a zero length string value of the object cpkiIdCertFileName), the value of this object will be a zero length string.")
_CpkiIdCertEndDate_Type = DateAndTime
_CpkiIdCertEndDate_Object = MibTableColumn
cpkiIdCertEndDate = _CpkiIdCertEndDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 8),
    _CpkiIdCertEndDate_Type()
)
cpkiIdCertEndDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIdCertEndDate.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIdCertEndDate.setReference("RFC 2459, Internet X.509 Public Key Infrastructure Certificate and CRL Profile, Section 4.1.2.5")
if mibBuilder.loadTexts:
    cpkiIdCertEndDate.setDescription("The time when the identity certificate validity ends, corresponding to the notAfter field in the certificate. If there is no certificate (as indicated by the zero length string value of the object cpkiIdCertFileName), the value of this object will be a zero length string.")


class _CpkiIdCertFingerPrint_Type(SnmpAdminString):
    """Custom type cpkiIdCertFingerPrint based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpkiIdCertFingerPrint_Type.__name__ = "SnmpAdminString"
_CpkiIdCertFingerPrint_Object = MibTableColumn
cpkiIdCertFingerPrint = _CpkiIdCertFingerPrint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 9),
    _CpkiIdCertFingerPrint_Type()
)
cpkiIdCertFingerPrint.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIdCertFingerPrint.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIdCertFingerPrint.setDescription("The MD5 fingerprint of the identity certificate in HEX string format. If there is no certificate (as indicated by a zero length string value of the object cpkiIdCertFileName), the value of this object will be a zero length string.")


class _CpkiIssuerCertFileName_Type(SnmpAdminString):
    """Custom type cpkiIssuerCertFileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpkiIssuerCertFileName_Type.__name__ = "SnmpAdminString"
_CpkiIssuerCertFileName_Object = MibTableColumn
cpkiIssuerCertFileName = _CpkiIssuerCertFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 10),
    _CpkiIssuerCertFileName_Type()
)
cpkiIssuerCertFileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIssuerCertFileName.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIssuerCertFileName.setDescription("The name of the file storing the issuer certificate. It is a unix style '/' seperated string representing the absolute path of the file in the file system of the device. If there is no issuer certificate obtained yet, the value of this object will be a zero length string. This object gets its non-zero length string value after a successful 'caauth' PKI support action triggered on the object cpkiAction. This object gets set to zero length string when the issuer certificate is deleted through a successful 'cadelete' action triggered on the object cpkiAction.")


class _CpkiIssuerCertSubjectName_Type(SnmpAdminString):
    """Custom type cpkiIssuerCertSubjectName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpkiIssuerCertSubjectName_Type.__name__ = "SnmpAdminString"
_CpkiIssuerCertSubjectName_Object = MibTableColumn
cpkiIssuerCertSubjectName = _CpkiIssuerCertSubjectName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 11),
    _CpkiIssuerCertSubjectName_Type()
)
cpkiIssuerCertSubjectName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIssuerCertSubjectName.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIssuerCertSubjectName.setReference("1. RFC 2459, Internet X.509 Public Key Infrastructure Certificate and CRL Profile, Section 4.1.2.6 2. RFC 2459, Internet X.509 Public Key Infrastructure Certificate and CRL Profile, Section 5.1.2.3")
if mibBuilder.loadTexts:
    cpkiIssuerCertSubjectName.setDescription("The issuer name (subject name in issuer certificate which will be the same as the issuer name in the identity certificate if present). If there is no certificate (as indicated by a zero length string value of the object cpkiIssuerCertFileName), the value will be a zero length string.")


class _CpkiIssuerCertSerialNum_Type(SnmpAdminString):
    """Custom type cpkiIssuerCertSerialNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpkiIssuerCertSerialNum_Type.__name__ = "SnmpAdminString"
_CpkiIssuerCertSerialNum_Object = MibTableColumn
cpkiIssuerCertSerialNum = _CpkiIssuerCertSerialNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 12),
    _CpkiIssuerCertSerialNum_Type()
)
cpkiIssuerCertSerialNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIssuerCertSerialNum.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIssuerCertSerialNum.setReference("RFC 2459, Internet X.509 Public Key Infrastructure Certificate and CRL Profile, Section 4.1.2.2")
if mibBuilder.loadTexts:
    cpkiIssuerCertSerialNum.setDescription("The serial number of the issuer certificate. If there is no certificate (as indicated by a zero length string value of the object cpkiIssuerCertFileName), the value will be a zero length string.")
_CpkiIssuerCertStartDate_Type = DateAndTime
_CpkiIssuerCertStartDate_Object = MibTableColumn
cpkiIssuerCertStartDate = _CpkiIssuerCertStartDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 13),
    _CpkiIssuerCertStartDate_Type()
)
cpkiIssuerCertStartDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIssuerCertStartDate.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIssuerCertStartDate.setReference("RFC 2459, Internet X.509 Public Key Infrastructure Certificate and CRL Profile, Section 4.1.2.5")
if mibBuilder.loadTexts:
    cpkiIssuerCertStartDate.setDescription("The time when the issuer certificate starts to be valid, corresponding to the notBefore field in the certificate. If there is no certificate (as indicated by a zero length string value of the object cpkiIssuerCertFileName), the value will be a zero length string.")
_CpkiIssuerCertEndDate_Type = DateAndTime
_CpkiIssuerCertEndDate_Object = MibTableColumn
cpkiIssuerCertEndDate = _CpkiIssuerCertEndDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 14),
    _CpkiIssuerCertEndDate_Type()
)
cpkiIssuerCertEndDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIssuerCertEndDate.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIssuerCertEndDate.setReference("RFC 2459, Internet X.509 Public Key Infrastructure Certificate and CRL Profile, Section 4.1.2.5")
if mibBuilder.loadTexts:
    cpkiIssuerCertEndDate.setDescription("The time when the issuer certificate validity ends, corresponding to the notAfter field on in the certificate. If there is no certificate (as indicated by a zero length string value of the object cpkiIssuerCertFileName), the value will be a zero length string.")


class _CpkiIssuerCertFingerPrint_Type(SnmpAdminString):
    """Custom type cpkiIssuerCertFingerPrint based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpkiIssuerCertFingerPrint_Type.__name__ = "SnmpAdminString"
_CpkiIssuerCertFingerPrint_Object = MibTableColumn
cpkiIssuerCertFingerPrint = _CpkiIssuerCertFingerPrint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 15),
    _CpkiIssuerCertFingerPrint_Type()
)
cpkiIssuerCertFingerPrint.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiIssuerCertFingerPrint.setStatus("current")
if mibBuilder.loadTexts:
    cpkiIssuerCertFingerPrint.setDescription("The MD5 fingerprint of the issuer's certificate in HEX string format. If there is no certificate (as indicated by a zero length string value of cpkiIssuerCertFileName), the value of this object will be a zero length string.")


class _CpkiRevokeCheckMethods_Type(OctetString):
    """Custom type cpkiRevokeCheckMethods based on OctetString"""
    defaultHexValue = "02000000000000000000000000000000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_CpkiRevokeCheckMethods_Type.__name__ = "OctetString"
_CpkiRevokeCheckMethods_Object = MibTableColumn
cpkiRevokeCheckMethods = _CpkiRevokeCheckMethods_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 16),
    _CpkiRevokeCheckMethods_Type()
)
cpkiRevokeCheckMethods.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiRevokeCheckMethods.setStatus("current")
if mibBuilder.loadTexts:
    cpkiRevokeCheckMethods.setDescription("Revocation checking methods list which is an ordered list of certificate revocation checking methods to be employed while verifying peer certificates issued by the CA corresponding to this trust point entry. The value of this object is a ordered list of one or more 1-octet values, where each 1-octet value corresponds to a method in the revocation checking method enumeration: none (1) - No revocation status checking needed; instead consider the certificate as not revoked. crl (2) - Use CRL for checking the revocation status of certificates. ocsp (3) - Use OCSP for checking the revocation status of certificates. If 'none' occures in the list, it should be the last value. The octets after the last value in the ordered list should be zero octets. The order in which the revocation checking methods occur within the value of this object determines the order the revocation checking methods are attempted during the verification of a peer certificate. The default value of this object (after row creation) contains only the revocation checking method 'crl'.")


class _CpkiOCSPurl_Type(SnmpAdminString):
    """Custom type cpkiOCSPurl based on SnmpAdminString"""
    defaultHexValue = ""

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpkiOCSPurl_Type.__name__ = "SnmpAdminString"
_CpkiOCSPurl_Object = MibTableColumn
cpkiOCSPurl = _CpkiOCSPurl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 17),
    _CpkiOCSPurl_Type()
)
cpkiOCSPurl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiOCSPurl.setStatus("current")
if mibBuilder.loadTexts:
    cpkiOCSPurl.setDescription("The contact http url of the external OCSP server for certificate revocation checking using OCSP protocol. The default value of this object (after row creation) is a zero length string")


class _CpkiAction_Type(CiscoPkiAction):
    """Custom type cpkiAction based on CiscoPkiAction"""
    defaultValue = 1


_CpkiAction_Type.__name__ = "CiscoPkiAction"
_CpkiAction_Object = MibTableColumn
cpkiAction = _CpkiAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 18),
    _CpkiAction_Type()
)
cpkiAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiAction.setStatus("current")
if mibBuilder.loadTexts:
    cpkiAction.setDescription("The PKI support action to be triggered for this trustpoint entry. The PKI support actions are steps in the certificate work-flow used to facilitate the configuration of the RSAkey-pair, identity certificate and CA certificates in a trustpoint. A PKI support action is triggered by setting this object to the corresponding value as defined in TC CiscoPkiAction. The value of this object and the values of the objects cpkiActionUrl and cpkiActionPassword are interpreted and applied together as single action trigger. All thease actions operate over the trustpoint and modify appropriate columns in the entry. An attempt to set this object when the value of the object cpkiActionResult is 'inProgress' will result in an inconsistentValue error. The work-flow nature of certificate operations requires that the trustpoint entry already exists. Some of the operation requires that some other previous operations are already performed successfully, as seen below. The following is a brief of each action semantics, its parameters and the result: 'caauth' - This action is used to authenticate a CA and configure its CA certificate/chain in this trustpoint. This is generally the first step in a certificate work-flow. It requires the parameter objects cpkiActionUrl and cpkiActionPassword set with appropriate values. The CA certificate/chain being installed should be available in PEM fromat in a file on bootflash. The filename is specified as 'bootflash:<filename>' as the value of the object cpkiActionUrl. On successful completion of the operation, the CA certificate fingerprint will be available as the value of the object cpkiIssuerCertFingerPrint and the value of the object cpkiLastActionResult will be 'needConfirm'. This action is to be followed up with a subsequent 'certconfirm' or 'certnoconfirm' as explained later, to complete the CA authentication process. 'cadelete' - This action is used to delete the CA certificate/chain from this trustpoint. On successful completion of the operation, the values of all issuer certificate related objects (cpkiIssuerCertFileName etc.) in this trustpoint entry will zero length strings. For this action to succeed, a CA certificate/chain should have been already configured through the 'caauth' action. 'certreq' - This action is used to generate a pkcs#10 certificate signing request (CSR) needed to obtain an identity certificate from the CA corresponding to this trustpoint entry. This entry should have a key-pair already associated (as indicated by non-zero value of cpkiKeyPairIndex in the entry). Also the CA certificate/ chain should have been already configured through the 'caauth' action. This action requires the parameter object cpkiActionPassword to be set with a password string which will be used as the 'challenge password' attribute in the CSR being created (the password being opional, it should be a zero length string if no password is being specified). On successful completion of the operation, the value of the object cpkiActionUrl will contain a file name string in the format 'bootflash:<filename>' which will contain the CSR generated in PEM format. This CSR has to be submitted to the CA to get the identity certificate. The process of submitting CSR to the CA and getting the identity certificate is a step not supported by this MIB currently. Once the identity certificate is obtained, it has to be installed in this trustpoint with a subsequent 'certimport' action explained next. 'certimport' - This action is used to import in this trustpoint, an idenetity certificate obtained from the corresponding CA for an earlier CSR generated (previous operation 'certreq'). It requires that the identity certificate being installed be available in PEM fromat in a file on bootflash. The filename is specified as 'bootflash:<filename>' as the value of the object cpkiActionUrl. On successful completion of the operation, the values of all identity certificate related objects (cpkiIdCertFileName etc.) in this entry will get filled with the appropriate strings as per the corresponding attributes in the identity certificate. 'certdelete' - This action is used to delete the identity certificate from this trustpoint. On successful completion of the operation, the values of all identity certificate related objects (cpkiIdCertFileName etc.) in this entry will become zero length strings. 'pkcs12import' - This action is used to import the key-pair, identity certificate and the CA certificate/chain in pkcs#12 format into this trustpoint. It requires that the file containing the import data be available on bootflash and whose filename be specified as 'bootflash:<filename>' as the value of the object cpkiActionUrl. It also requires that the parameter object cpkiActionPassword to be set with a password string to be used for decoding the pkcs#12 data. On successful completion of the operation, an entry in the cpkiRSAKeyPairTable will be created corresponding to the imported key-pair and it will be named using the trustpoint name specified. Secondly, the values of all identity certificate related objects (cpkiIdCertFileName etc.) and the values of all issuer certificate related objects (cpkiIssuerCertFileName etc.)in this entry will get filled with the appropriate strings as per the corresponding attributes in the identity and CA certificates respectively. 'pkcs12export' - This action is used to export the key-pair, identity certificate and the CA certificate/chain in pkcs#12 format from this trustpoint. It requires that the filename to contain the exported data be specified as 'bootflash:<filename>' as the value of the object cpkiActionUrl. It also requires that the parameter object cpkiActionPassword to be set with a password string to be used for encoding the pkcs#12 data. On successful completion of the operation, the exported data will be available on bootflash in the specified file. 'certconfirm' - This action is used to confirm as acceptable, the certificate fingerprint for the action 'caauth' in this trustpoint As mentioned earlier, the certificate fingerprint is available as the value of the object cpkiIssuerCertFingerPrint and the value of the object cpkiActionResult will be 'needConfirm' after a successfull 'caauth' action on a trustpoint. On successful completion of the 'certconfirm' operation, values of all issuer certificate related objects (cpkiIssuerCertFileName etc.) in this entry get filled with the appropriate strings as per the attributes in the CA certificate. 'certnoconfirm' - This action is used to confirm as not acceptable, the certificate fingerprint for the action 'caauth. As mentioned earlier, the certificate fingerprint is available as the value of the object cpkiIssuerCertFingerPrint and the value of the object cpkiActionResult will be 'needConfirm' after a successfull 'caauth' action on a trustpoint. On successful completion of the 'certnoconfirm' action subsequent to a 'caauth' action, the import pending CA certificate/chain will be rejected. 'forcecertdelete' - Same as 'certdelete' but the operation is forced even if the certificate being deleted is the last-most one. 'crlimport' - This action is used to import in this trustpoint, the CRL obtained from the corresponding CA. It requires that the CRL being imported be available in PEM fromat in a file on bootflash. The filename is specified as 'bootflash:<filename>' as the value of the object cpkiActionUrl. On successful completion of the operation, the CRL will be installed in the trustpoint. For this action to succeed, a CA certificate/chain should have been already configured through the 'caauth' action. 'crldelete' - This action is used to delete the CRL from a trustpoint. This action does not require any parameters. On successful completion of any of the above actions, the result object cpkiActionResult will have the value 'success'. on any error during the execution of the action, the object cpkiActionResult will be set with the value 'failed' and the object cpkiActionFailureReason will have the appropriate failure message string. An attempt to set this object with a value other than 'certconfirm' or 'certnoconfirm', when the value of the object cpkiActionResult is 'needConfirm', will result in an inconsistentValue error. All Actions are done on existing entry, action trigger is not allowed as part of row creation. Retrieving the value of this object via SNMP will always return 'noop'. ")
_CpkiActionUrl_Type = SnmpAdminString
_CpkiActionUrl_Object = MibTableColumn
cpkiActionUrl = _CpkiActionUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 19),
    _CpkiActionUrl_Type()
)
cpkiActionUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiActionUrl.setStatus("current")
if mibBuilder.loadTexts:
    cpkiActionUrl.setDescription("The value of this object indicates the filename containig the input or output certificate data needed for the PKI support action being triggered on this entry. The filename should pe specified as 'bootflash:<filename>' and it should be available on bootflash or get created on bootflash depending upon the action being triggered. ")


class _CpkiActionPassword_Type(SnmpAdminString):
    """Custom type cpkiActionPassword based on SnmpAdminString"""
    defaultHexValue = ""

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CpkiActionPassword_Type.__name__ = "SnmpAdminString"
_CpkiActionPassword_Object = MibTableColumn
cpkiActionPassword = _CpkiActionPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 20),
    _CpkiActionPassword_Type()
)
cpkiActionPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiActionPassword.setStatus("current")
if mibBuilder.loadTexts:
    cpkiActionPassword.setDescription("The value of this object indicates the password required to perform the PKI support action being triggered. This password is required to be specified only for 'certreq', 'importpkcs12' and 'exportpkcs12' actions. For security reasons, the value of this object, whenever it is retrieved by the management prototcol, is always the zero length string. ")
_CpkiLastAction_Type = CiscoPkiAction
_CpkiLastAction_Object = MibTableColumn
cpkiLastAction = _CpkiLastAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 21),
    _CpkiLastAction_Type()
)
cpkiLastAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiLastAction.setStatus("current")
if mibBuilder.loadTexts:
    cpkiLastAction.setDescription("The PKI support action attempted last. In otherwords, the value attempted to be set for cpkiAction object last. If no action has been triggered for the trustpoint after its creation, then retrieving the value of this object will return 'noop'.")
_CpkiLastActionResult_Type = CiscoPkiActionResult
_CpkiLastActionResult_Object = MibTableColumn
cpkiLastActionResult = _CpkiLastActionResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 22),
    _CpkiLastActionResult_Type()
)
cpkiLastActionResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiLastActionResult.setStatus("current")
if mibBuilder.loadTexts:
    cpkiLastActionResult.setDescription("The result of the execution of the last PKI support action (represented by the value of cpkiLastAction). When the value of this object is 'inProgress', an attempt to set the value of cpkiAction object will return inConsistentError. ")
_CpkiLastActionFailureReason_Type = SnmpAdminString
_CpkiLastActionFailureReason_Object = MibTableColumn
cpkiLastActionFailureReason = _CpkiLastActionFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 23),
    _CpkiLastActionFailureReason_Type()
)
cpkiLastActionFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpkiLastActionFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    cpkiLastActionFailureReason.setDescription("The failure reason description for the failed execution of PKI support action. If the object cpkiActionResult has the value 'failed', then this object contains the reason string as to why it failed. Otherwise, the value of this object is a zero length string. ")


class _CpkiTrustPointStorageType_Type(StorageType):
    """Custom type cpkiTrustPointStorageType based on StorageType"""
    defaultValue = 3


_CpkiTrustPointStorageType_Type.__name__ = "StorageType"
_CpkiTrustPointStorageType_Object = MibTableColumn
cpkiTrustPointStorageType = _CpkiTrustPointStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 24),
    _CpkiTrustPointStorageType_Type()
)
cpkiTrustPointStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiTrustPointStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpkiTrustPointStorageType.setDescription("The storage type for this conceptual row.")
_CpkiTrustPointConfigRowStatus_Type = RowStatus
_CpkiTrustPointConfigRowStatus_Object = MibTableColumn
cpkiTrustPointConfigRowStatus = _CpkiTrustPointConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 1, 1, 2, 1, 25),
    _CpkiTrustPointConfigRowStatus_Type()
)
cpkiTrustPointConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpkiTrustPointConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpkiTrustPointConfigRowStatus.setDescription("The conceptual row status of the trustpoint entry. After row creation, the value of this object will become active(1) as there is no prerequisite of certain objects to be set to make this object active. The various read-only objects of the row can be populated only by means of the various PKI support actions attempted by setting the cpkiAction object with appropriate value. Except the read-only objects mentioned, all other objects of the entry can be modified when the row is active subject to the restrictions, if any, specified for each")
_CpkiMIBConform_ObjectIdentity = ObjectIdentity
cpkiMIBConform = _CpkiMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 2)
)
_CpkiMIBCompliances_ObjectIdentity = ObjectIdentity
cpkiMIBCompliances = _CpkiMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 2, 1)
)
_CpkiMIBGroups_ObjectIdentity = ObjectIdentity
cpkiMIBGroups = _CpkiMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 2, 2)
)

# Managed Objects groups

cpkiConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 2, 2, 1)
)
cpkiConfigGroup.setObjects(
      *(("CISCO-PKI-PARTICIPATION-MIB", "cpkiRSAKeyPairId"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiRSAKeyPairSize"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiRSAPvtKeyFileName"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiRSAKeyPairExportable"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiRSAKeyPairStorageType"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiRSAKeyPairConfigRowStatus"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiTrustPointId"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiKeyPairName"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIdCertFileName"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIdCertSubjectName"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIdCertSerialNum"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIdCertStartDate"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIdCertEndDate"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIdCertFingerPrint"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIssuerCertFileName"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIssuerCertSubjectName"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIssuerCertSerialNum"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIssuerCertStartDate"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIssuerCertEndDate"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiIssuerCertFingerPrint"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiRevokeCheckMethods"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiOCSPurl"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiAction"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiActionUrl"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiActionPassword"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiLastAction"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiLastActionResult"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiLastActionFailureReason"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiTrustPointStorageType"),
        ("CISCO-PKI-PARTICIPATION-MIB", "cpkiTrustPointConfigRowStatus"))
)
if mibBuilder.loadTexts:
    cpkiConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpkiConfigGroup.setDescription("A collection of objects for configurations of the PKI support ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cpkiMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 505, 2, 1, 1)
)
cpkiMIBCompliance.setObjects(
    ("CISCO-PKI-PARTICIPATION-MIB", "cpkiConfigGroup")
)
if mibBuilder.loadTexts:
    cpkiMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpkiMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-PKI-PARTICIPATION-MIB.my. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PKI-PARTICIPATION-MIB",
    **{"CiscoPkiAction": CiscoPkiAction,
       "CiscoPkiActionResult": CiscoPkiActionResult,
       "cpkiMIB": cpkiMIB,
       "cpkiMIBNotifs": cpkiMIBNotifs,
       "cpkiMIBObjects": cpkiMIBObjects,
       "cpkiConfig": cpkiConfig,
       "cpkiRSAKeyPairTable": cpkiRSAKeyPairTable,
       "cpkiRSAKeyPairEntry": cpkiRSAKeyPairEntry,
       "cpkiRSAKeyPairName": cpkiRSAKeyPairName,
       "cpkiRSAKeyPairId": cpkiRSAKeyPairId,
       "cpkiRSAKeyPairSize": cpkiRSAKeyPairSize,
       "cpkiRSAPvtKeyFileName": cpkiRSAPvtKeyFileName,
       "cpkiRSAKeyPairExportable": cpkiRSAKeyPairExportable,
       "cpkiRSAKeyPairStorageType": cpkiRSAKeyPairStorageType,
       "cpkiRSAKeyPairConfigRowStatus": cpkiRSAKeyPairConfigRowStatus,
       "cpkiTrustPointTable": cpkiTrustPointTable,
       "cpkiTrustPointEntry": cpkiTrustPointEntry,
       "cpkiTrustPointName": cpkiTrustPointName,
       "cpkiTrustPointId": cpkiTrustPointId,
       "cpkiKeyPairName": cpkiKeyPairName,
       "cpkiIdCertFileName": cpkiIdCertFileName,
       "cpkiIdCertSubjectName": cpkiIdCertSubjectName,
       "cpkiIdCertSerialNum": cpkiIdCertSerialNum,
       "cpkiIdCertStartDate": cpkiIdCertStartDate,
       "cpkiIdCertEndDate": cpkiIdCertEndDate,
       "cpkiIdCertFingerPrint": cpkiIdCertFingerPrint,
       "cpkiIssuerCertFileName": cpkiIssuerCertFileName,
       "cpkiIssuerCertSubjectName": cpkiIssuerCertSubjectName,
       "cpkiIssuerCertSerialNum": cpkiIssuerCertSerialNum,
       "cpkiIssuerCertStartDate": cpkiIssuerCertStartDate,
       "cpkiIssuerCertEndDate": cpkiIssuerCertEndDate,
       "cpkiIssuerCertFingerPrint": cpkiIssuerCertFingerPrint,
       "cpkiRevokeCheckMethods": cpkiRevokeCheckMethods,
       "cpkiOCSPurl": cpkiOCSPurl,
       "cpkiAction": cpkiAction,
       "cpkiActionUrl": cpkiActionUrl,
       "cpkiActionPassword": cpkiActionPassword,
       "cpkiLastAction": cpkiLastAction,
       "cpkiLastActionResult": cpkiLastActionResult,
       "cpkiLastActionFailureReason": cpkiLastActionFailureReason,
       "cpkiTrustPointStorageType": cpkiTrustPointStorageType,
       "cpkiTrustPointConfigRowStatus": cpkiTrustPointConfigRowStatus,
       "cpkiMIBConform": cpkiMIBConform,
       "cpkiMIBCompliances": cpkiMIBCompliances,
       "cpkiMIBCompliance": cpkiMIBCompliance,
       "cpkiMIBGroups": cpkiMIBGroups,
       "cpkiConfigGroup": cpkiConfigGroup}
)
