# SNMP MIB module (DOCS-IETF-BPI2-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-IETF-BPI2-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:57 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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

(DateAndTime,
 DisplayString,
 MacAddress,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

docsIetfBpi2MIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 9999)
)
if mibBuilder.loadTexts:
    docsIetfBpi2MIB.setRevisions(
        ("2004-09-07 17:00",)
    )
if mibBuilder.loadTexts:
    docsIetfBpi2MIB.setLastUpdated("200409071700Z")
if mibBuilder.loadTexts:
    docsIetfBpi2MIB.setOrganization("IETF IP over Cable Data Network (IPCDN) Working Group")
if mibBuilder.loadTexts:
    docsIetfBpi2MIB.setContactInfo("--------------------------------------- Stuart M. Green Postal: ADC Telecommunications, Inc. Mailstop 1641 8 Technology Drive Westborough, MA 01581 U.S.A. Tel: +1 508 870 2554 E-mail: stuart.green@adc.com --------------------------------------- Kaz Ozawa Cable Modem & Network Dept. Server & Network Div. TOSHIBA CORPORATION Digital Media Network Company 1-1, Shibaura 1-Chome Minato-ku, Tokyo 105-8001 Japan Phone: +81-3-3457-2726 FAX: +81-3-5444-9359 Email: Kazuyoshi.Ozawa@toshiba.co.jp --------------------------------------- Alexander Katsnelson Postal: Cable Television Laboratories, Inc. 858 Coal Creek Circle Louisville, CO 80027- 9750 U.S.A. Tel: +1 303 661 9100 Fax: +1 303 661 9199 E-mail: a.katsnelson@cablelabs.com --------------------------------------- Eduardo Cardona Postal: Cable Television Laboratories, Inc. 858 Coal Creek Circle Louisville, CO 80027- 9750 U.S.A. Tel: +1 303 661 9100 Fax: +1 303 661 9199 E-mail: e.cardona@cablelabs.com --------------------------------------- IETF IPCDN Working Group General Discussion: ipcdn@ietf.org Subscribe: http://www.ietf.org/mailman/listinfo/ipcdn. Archive: ftp://ftp.ietf.org/ietf-mail-archive/ipcdn. Co-chairs: Richard Woundy, rwoundy@cisco.com Jean-Francois Mule, jfm@cablelabs.com")
if mibBuilder.loadTexts:
    docsIetfBpi2MIB.setDescription("This is the MIB module for the DOCSIS Baseline Privacy Plus Interface (BPI+) at cable modems (CMs) and cable modem termination systems (CMTSs). Copyright (C) The Internet Society (2004). This version of this MIB module is part of RFC XXXX; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class DocsX509ASN1DEREncodedCertificate(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 4096),
    )

    if mibBuilder.loadTexts:
        description = "An X509 digital certificate encoded as an ASN.1 DER object."


class DocsSAId(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )

    if mibBuilder.loadTexts:
        description = "Security Association identifier (SAId)"
    if mibBuilder.loadTexts:
        reference = " DOCSIS Baseline Privacy Plus Interface specification, Section 2.1.3 BPI+ Security Associations"


class DocsSAIdOrZero(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 16383),
    )

    if mibBuilder.loadTexts:
        description = "Security Association identifier (SAId). The value zero indicates the SAId is yet to be determined"
    if mibBuilder.loadTexts:
        reference = " DOCSIS Baseline Privacy Plus Interface specification, Section 2.1.3 BPI+ Security Associations"


class DocsBpkmSAType(TextualConvention, Integer32):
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
        *(("none", 0),
          ("primary", 1),
          ("static", 2),
          ("dynamic", 3))
    )

    if mibBuilder.loadTexts:
        description = "The type of security association (SA). The values of the named-numbers are associated with the BPKM SA-Type attributes: 'primary' corresponds to code '1', 'static' to code '2' 'dynamic' to code '3'. 'none' value must only be used if the SA type has yet to be determined."
    if mibBuilder.loadTexts:
        reference = "DOCSIS Baseline Privacy Plus Interface specification, Section 4.2.2.24"


class DocsBpkmDataEncryptAlg(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("des56CbcMode", 1),
          ("des40CbcMode", 2),
          ("t3Des128CbcMode", 3),
          ("aes128CbcMode", 4),
          ("aes256CbcMode", 5))
    )

    if mibBuilder.loadTexts:
        description = "The list of data encryption algorithms defined for the DOCSIS interface in the BPKM cryptographic-suite parameter. The Value 'none' is indicates that the SAID being referenced has no data encryption."
    if mibBuilder.loadTexts:
        reference = "DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.20."


class DocsBpkmDataAuthentAlg(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("hmacSha196", 1))
    )

    if mibBuilder.loadTexts:
        description = "The list of data integrity algorithms defined for the DOCSIS interface in the BPKM cryptographic-suite parameter. The value 'none' indicates no data integrity is used for the SAID being referenced."
    if mibBuilder.loadTexts:
        reference = "DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.20."


# MIB Managed Objects in the order of their OIDs

_DocsIetfBpi2Notification_ObjectIdentity = ObjectIdentity
docsIetfBpi2Notification = _DocsIetfBpi2Notification_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 0)
)
_DocsIetfBpi2MIBObjects_ObjectIdentity = ObjectIdentity
docsIetfBpi2MIBObjects = _DocsIetfBpi2MIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 1)
)
_DocsIetfBpi2CmObjects_ObjectIdentity = ObjectIdentity
docsIetfBpi2CmObjects = _DocsIetfBpi2CmObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1)
)
_DocsIetfBpi2CmBaseTable_Object = MibTable
docsIetfBpi2CmBaseTable = _DocsIetfBpi2CmBaseTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmBaseTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmBaseTable.setDescription("This table describes the basic and authorization related Baseline Privacy Plus attributes of each CM MAC interface.")
_DocsIetfBpi2CmBaseEntry_Object = MibTableRow
docsIetfBpi2CmBaseEntry = _DocsIetfBpi2CmBaseEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1)
)
docsIetfBpi2CmBaseEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmBaseEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmBaseEntry.setDescription("Each entry contains objects describing attributes of one CM MAC interface. An entry in this table exists for each ifEntry with an ifType of docsCableMaclayer(127).")
_DocsIetfBpi2CmPrivacyEnable_Type = TruthValue
_DocsIetfBpi2CmPrivacyEnable_Object = MibTableColumn
docsIetfBpi2CmPrivacyEnable = _DocsIetfBpi2CmPrivacyEnable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 1),
    _DocsIetfBpi2CmPrivacyEnable_Type()
)
docsIetfBpi2CmPrivacyEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmPrivacyEnable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmPrivacyEnable.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.1.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmPrivacyEnable.setDescription("This object identifies whether this CM is provisioned to run Baseline Privacy Plus.")


class _DocsIetfBpi2CmPublicKey_Type(OctetString):
    """Custom type docsIetfBpi2CmPublicKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 524),
    )


_DocsIetfBpi2CmPublicKey_Type.__name__ = "OctetString"
_DocsIetfBpi2CmPublicKey_Object = MibTableColumn
docsIetfBpi2CmPublicKey = _DocsIetfBpi2CmPublicKey_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 2),
    _DocsIetfBpi2CmPublicKey_Type()
)
docsIetfBpi2CmPublicKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmPublicKey.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmPublicKey.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.4.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmPublicKey.setDescription("The value of this object is a DER-encoded RSAPublicKey ASN.1 type string, as defined in the RSA Encryption Standard (PKCS #1), corresponding to the public key of the CM.")


class _DocsIetfBpi2CmAuthState_Type(Integer32):
    """Custom type docsIetfBpi2CmAuthState based on Integer32"""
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
        *(("start", 1),
          ("authWait", 2),
          ("authorized", 3),
          ("reauthWait", 4),
          ("authRejectWait", 5),
          ("silent", 6))
    )


_DocsIetfBpi2CmAuthState_Type.__name__ = "Integer32"
_DocsIetfBpi2CmAuthState_Object = MibTableColumn
docsIetfBpi2CmAuthState = _DocsIetfBpi2CmAuthState_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 3),
    _DocsIetfBpi2CmAuthState_Type()
)
docsIetfBpi2CmAuthState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthState.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthState.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.1.2.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthState.setDescription("The value of this object is the state of the CM authorization FSM. The start state indicates that FSM is in its initial state.")


class _DocsIetfBpi2CmAuthKeySequenceNumber_Type(Integer32):
    """Custom type docsIetfBpi2CmAuthKeySequenceNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_DocsIetfBpi2CmAuthKeySequenceNumber_Type.__name__ = "Integer32"
_DocsIetfBpi2CmAuthKeySequenceNumber_Object = MibTableColumn
docsIetfBpi2CmAuthKeySequenceNumber = _DocsIetfBpi2CmAuthKeySequenceNumber_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 4),
    _DocsIetfBpi2CmAuthKeySequenceNumber_Type()
)
docsIetfBpi2CmAuthKeySequenceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthKeySequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthKeySequenceNumber.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.2 and 4.2.2.10.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthKeySequenceNumber.setDescription("The value of this object is the most recent authorization key sequence number for this FSM.")
_DocsIetfBpi2CmAuthExpiresOld_Type = DateAndTime
_DocsIetfBpi2CmAuthExpiresOld_Object = MibTableColumn
docsIetfBpi2CmAuthExpiresOld = _DocsIetfBpi2CmAuthExpiresOld_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 5),
    _DocsIetfBpi2CmAuthExpiresOld_Type()
)
docsIetfBpi2CmAuthExpiresOld.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthExpiresOld.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthExpiresOld.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.2 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthExpiresOld.setDescription("The value of this object is the actual clock time for expiration of the immediate predecessor of the most recent authorization key for this FSM. If this FSM has only one authorization key, then the value is the time of activation of this FSM.")
_DocsIetfBpi2CmAuthExpiresNew_Type = DateAndTime
_DocsIetfBpi2CmAuthExpiresNew_Object = MibTableColumn
docsIetfBpi2CmAuthExpiresNew = _DocsIetfBpi2CmAuthExpiresNew_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 6),
    _DocsIetfBpi2CmAuthExpiresNew_Type()
)
docsIetfBpi2CmAuthExpiresNew.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthExpiresNew.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthExpiresNew.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.2 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthExpiresNew.setDescription("The value of this object is the actual clock time for expiration of the most recent authorization key for this FSM.")
_DocsIetfBpi2CmAuthReset_Type = TruthValue
_DocsIetfBpi2CmAuthReset_Object = MibTableColumn
docsIetfBpi2CmAuthReset = _DocsIetfBpi2CmAuthReset_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 7),
    _DocsIetfBpi2CmAuthReset_Type()
)
docsIetfBpi2CmAuthReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthReset.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthReset.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.1.2.3.4.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthReset.setDescription("Setting this object to 'true' generates a Reauthorize event in the authorization FSM. Reading this object always returns FALSE. This object is for testing purposes only and therefore it does not require to be associated with a last reset object.")


class _DocsIetfBpi2CmAuthGraceTime_Type(Integer32):
    """Custom type docsIetfBpi2CmAuthGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6047999),
    )


_DocsIetfBpi2CmAuthGraceTime_Type.__name__ = "Integer32"
_DocsIetfBpi2CmAuthGraceTime_Object = MibTableColumn
docsIetfBpi2CmAuthGraceTime = _DocsIetfBpi2CmAuthGraceTime_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 8),
    _DocsIetfBpi2CmAuthGraceTime_Type()
)
docsIetfBpi2CmAuthGraceTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthGraceTime.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.1.1.1.3.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthGraceTime.setDescription("The value of this object is the grace time for an authorization key in seconds. A CM is expected to start trying to get a new authorization key beginning AuthGraceTime seconds before the most recent authorization key actually expires.")


class _DocsIetfBpi2CmTEKGraceTime_Type(Integer32):
    """Custom type docsIetfBpi2CmTEKGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 302399),
    )


_DocsIetfBpi2CmTEKGraceTime_Type.__name__ = "Integer32"
_DocsIetfBpi2CmTEKGraceTime_Object = MibTableColumn
docsIetfBpi2CmTEKGraceTime = _DocsIetfBpi2CmTEKGraceTime_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 9),
    _DocsIetfBpi2CmTEKGraceTime_Type()
)
docsIetfBpi2CmTEKGraceTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKGraceTime.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.1.1.1.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKGraceTime.setDescription("The value of this object is the grace time for the TEK in seconds. The CM is expected to start trying to acquire a new TEK beginning TEK GraceTime seconds before the expiration of the most recent TEK.")


class _DocsIetfBpi2CmAuthWaitTimeout_Type(Integer32):
    """Custom type docsIetfBpi2CmAuthWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_DocsIetfBpi2CmAuthWaitTimeout_Type.__name__ = "Integer32"
_DocsIetfBpi2CmAuthWaitTimeout_Object = MibTableColumn
docsIetfBpi2CmAuthWaitTimeout = _DocsIetfBpi2CmAuthWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 10),
    _DocsIetfBpi2CmAuthWaitTimeout_Type()
)
docsIetfBpi2CmAuthWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthWaitTimeout.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.1.1.1.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthWaitTimeout.setDescription("The value of this object is the Authorize Wait Timeout in second.")


class _DocsIetfBpi2CmReauthWaitTimeout_Type(Integer32):
    """Custom type docsIetfBpi2CmReauthWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_DocsIetfBpi2CmReauthWaitTimeout_Type.__name__ = "Integer32"
_DocsIetfBpi2CmReauthWaitTimeout_Object = MibTableColumn
docsIetfBpi2CmReauthWaitTimeout = _DocsIetfBpi2CmReauthWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 11),
    _DocsIetfBpi2CmReauthWaitTimeout_Type()
)
docsIetfBpi2CmReauthWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmReauthWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmReauthWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmReauthWaitTimeout.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.1.1.1.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmReauthWaitTimeout.setDescription("The value of this object is the Reauthorize Wait Timeout in seconds.")


class _DocsIetfBpi2CmOpWaitTimeout_Type(Integer32):
    """Custom type docsIetfBpi2CmOpWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_DocsIetfBpi2CmOpWaitTimeout_Type.__name__ = "Integer32"
_DocsIetfBpi2CmOpWaitTimeout_Object = MibTableColumn
docsIetfBpi2CmOpWaitTimeout = _DocsIetfBpi2CmOpWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 12),
    _DocsIetfBpi2CmOpWaitTimeout_Type()
)
docsIetfBpi2CmOpWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmOpWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmOpWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmOpWaitTimeout.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.1.1.1.4.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmOpWaitTimeout.setDescription("The value of this object is the Operational Wait Timeout in seconds.")


class _DocsIetfBpi2CmRekeyWaitTimeout_Type(Integer32):
    """Custom type docsIetfBpi2CmRekeyWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_DocsIetfBpi2CmRekeyWaitTimeout_Type.__name__ = "Integer32"
_DocsIetfBpi2CmRekeyWaitTimeout_Object = MibTableColumn
docsIetfBpi2CmRekeyWaitTimeout = _DocsIetfBpi2CmRekeyWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 13),
    _DocsIetfBpi2CmRekeyWaitTimeout_Type()
)
docsIetfBpi2CmRekeyWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmRekeyWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmRekeyWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmRekeyWaitTimeout.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.1.1.1.5.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmRekeyWaitTimeout.setDescription("The value of this object is the Rekey Wait Timeout in seconds.")


class _DocsIetfBpi2CmAuthRejectWaitTimeout_Type(Integer32):
    """Custom type docsIetfBpi2CmAuthRejectWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_DocsIetfBpi2CmAuthRejectWaitTimeout_Type.__name__ = "Integer32"
_DocsIetfBpi2CmAuthRejectWaitTimeout_Object = MibTableColumn
docsIetfBpi2CmAuthRejectWaitTimeout = _DocsIetfBpi2CmAuthRejectWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 14),
    _DocsIetfBpi2CmAuthRejectWaitTimeout_Type()
)
docsIetfBpi2CmAuthRejectWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejectWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejectWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejectWaitTimeout.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.1.1.1.7.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejectWaitTimeout.setDescription("The value of this object is the Authorization Reject Wait Timeout in seconds.")


class _DocsIetfBpi2CmSAMapWaitTimeout_Type(Integer32):
    """Custom type docsIetfBpi2CmSAMapWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_DocsIetfBpi2CmSAMapWaitTimeout_Type.__name__ = "Integer32"
_DocsIetfBpi2CmSAMapWaitTimeout_Object = MibTableColumn
docsIetfBpi2CmSAMapWaitTimeout = _DocsIetfBpi2CmSAMapWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 15),
    _DocsIetfBpi2CmSAMapWaitTimeout_Type()
)
docsIetfBpi2CmSAMapWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmSAMapWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmSAMapWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmSAMapWaitTimeout.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.1.1.1.8.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmSAMapWaitTimeout.setDescription("The value of this object is the retransmission interval, in seconds, of SA Map Requests from the MAP Wait state.")


class _DocsIetfBpi2CmSAMapMaxRetries_Type(Integer32):
    """Custom type docsIetfBpi2CmSAMapMaxRetries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_DocsIetfBpi2CmSAMapMaxRetries_Type.__name__ = "Integer32"
_DocsIetfBpi2CmSAMapMaxRetries_Object = MibTableColumn
docsIetfBpi2CmSAMapMaxRetries = _DocsIetfBpi2CmSAMapMaxRetries_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 16),
    _DocsIetfBpi2CmSAMapMaxRetries_Type()
)
docsIetfBpi2CmSAMapMaxRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmSAMapMaxRetries.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmSAMapMaxRetries.setUnits("count")
if mibBuilder.loadTexts:
    docsIetfBpi2CmSAMapMaxRetries.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.1.1.1.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmSAMapMaxRetries.setDescription("The value of this object is the maximum number of Map Request retries allowed.")
_DocsIetfBpi2CmAuthentInfos_Type = Counter32
_DocsIetfBpi2CmAuthentInfos_Object = MibTableColumn
docsIetfBpi2CmAuthentInfos = _DocsIetfBpi2CmAuthentInfos_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 17),
    _DocsIetfBpi2CmAuthentInfos_Type()
)
docsIetfBpi2CmAuthentInfos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthentInfos.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthentInfos.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthentInfos.setDescription("The value of this object is the count of times the CM has transmitted an Authentication Information message. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmAuthRequests_Type = Counter32
_DocsIetfBpi2CmAuthRequests_Object = MibTableColumn
docsIetfBpi2CmAuthRequests = _DocsIetfBpi2CmAuthRequests_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 18),
    _DocsIetfBpi2CmAuthRequests_Type()
)
docsIetfBpi2CmAuthRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRequests.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRequests.setDescription("The value of this object is the count of times the CM has transmitted an Authorization Request message. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmAuthReplies_Type = Counter32
_DocsIetfBpi2CmAuthReplies_Object = MibTableColumn
docsIetfBpi2CmAuthReplies = _DocsIetfBpi2CmAuthReplies_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 19),
    _DocsIetfBpi2CmAuthReplies_Type()
)
docsIetfBpi2CmAuthReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthReplies.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthReplies.setDescription("The value of this object is the count of times the CM has received an Authorization Reply message. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmAuthRejects_Type = Counter32
_DocsIetfBpi2CmAuthRejects_Object = MibTableColumn
docsIetfBpi2CmAuthRejects = _DocsIetfBpi2CmAuthRejects_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 20),
    _DocsIetfBpi2CmAuthRejects_Type()
)
docsIetfBpi2CmAuthRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejects.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.3.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejects.setDescription("The value of this object is the count of times the CM has received an Authorization Reject message. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmAuthInvalids_Type = Counter32
_DocsIetfBpi2CmAuthInvalids_Object = MibTableColumn
docsIetfBpi2CmAuthInvalids = _DocsIetfBpi2CmAuthInvalids_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 21),
    _DocsIetfBpi2CmAuthInvalids_Type()
)
docsIetfBpi2CmAuthInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthInvalids.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthInvalids.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.7.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthInvalids.setDescription("The value of this object is the count of times the CM has received an Authorization Invalid message. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")


class _DocsIetfBpi2CmAuthRejectErrorCode_Type(Integer32):
    """Custom type docsIetfBpi2CmAuthRejectErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              8,
              11)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("unauthorizedCm", 3),
          ("unauthorizedSaid", 4),
          ("permanentAuthorizationFailure", 8),
          ("timeOfDayNotAcquired", 11))
    )


_DocsIetfBpi2CmAuthRejectErrorCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CmAuthRejectErrorCode_Object = MibTableColumn
docsIetfBpi2CmAuthRejectErrorCode = _DocsIetfBpi2CmAuthRejectErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 22),
    _DocsIetfBpi2CmAuthRejectErrorCode_Type()
)
docsIetfBpi2CmAuthRejectErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejectErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejectErrorCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.3 and 4.2.2.15.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejectErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent Authorization Reject message received by the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Authorization Reject message has been received since reboot.")


class _DocsIetfBpi2CmAuthRejectErrorString_Type(SnmpAdminString):
    """Custom type docsIetfBpi2CmAuthRejectErrorString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsIetfBpi2CmAuthRejectErrorString_Type.__name__ = "SnmpAdminString"
_DocsIetfBpi2CmAuthRejectErrorString_Object = MibTableColumn
docsIetfBpi2CmAuthRejectErrorString = _DocsIetfBpi2CmAuthRejectErrorString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 23),
    _DocsIetfBpi2CmAuthRejectErrorString_Type()
)
docsIetfBpi2CmAuthRejectErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejectErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejectErrorString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.3 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthRejectErrorString.setDescription("The value of this object is the text string in most recent Authorization Reject message received by the CM. This is a zero length string if no Authorization Reject message has been received since reboot.")


class _DocsIetfBpi2CmAuthInvalidErrorCode_Type(Integer32):
    """Custom type docsIetfBpi2CmAuthInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("unauthorizedCm", 3),
          ("unsolicited", 5),
          ("invalidKeySequence", 6),
          ("keyRequestAuthenticationFailure", 7))
    )


_DocsIetfBpi2CmAuthInvalidErrorCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CmAuthInvalidErrorCode_Object = MibTableColumn
docsIetfBpi2CmAuthInvalidErrorCode = _DocsIetfBpi2CmAuthInvalidErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 24),
    _DocsIetfBpi2CmAuthInvalidErrorCode_Type()
)
docsIetfBpi2CmAuthInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthInvalidErrorCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.7 and 4.2.2.15.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthInvalidErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent Authorization Invalid message received by the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Authorization Invalid message has been received since reboot.")


class _DocsIetfBpi2CmAuthInvalidErrorString_Type(SnmpAdminString):
    """Custom type docsIetfBpi2CmAuthInvalidErrorString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsIetfBpi2CmAuthInvalidErrorString_Type.__name__ = "SnmpAdminString"
_DocsIetfBpi2CmAuthInvalidErrorString_Object = MibTableColumn
docsIetfBpi2CmAuthInvalidErrorString = _DocsIetfBpi2CmAuthInvalidErrorString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 1, 1, 25),
    _DocsIetfBpi2CmAuthInvalidErrorString_Type()
)
docsIetfBpi2CmAuthInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthInvalidErrorString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.7 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmAuthInvalidErrorString.setDescription("The value of this object is the text string in most recent Authorization Invalid message received by the CM. This is a zero length string if no Authorization Invalid message has been received since reboot.")
_DocsIetfBpi2CmTEKTable_Object = MibTable
docsIetfBpi2CmTEKTable = _DocsIetfBpi2CmTEKTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKTable.setDescription("This table describes the attributes of each CM Traffic Encryption Key (TEK) association. The CM maintains (no more than) one TEK association per SAID per CM MAC interface.")
_DocsIetfBpi2CmTEKEntry_Object = MibTableRow
docsIetfBpi2CmTEKEntry = _DocsIetfBpi2CmTEKEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1)
)
docsIetfBpi2CmTEKEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKSAId"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKEntry.setDescription("Each entry contains objects describing the TEK association attributes of one SAID. The CM MUST create one entry per SAID, regardless of whether the SAID was obtained from a Registration Response message, from an Authorization Reply message, or from any dynamic SAID establishment mechanisms.")
_DocsIetfBpi2CmTEKSAId_Type = DocsSAId
_DocsIetfBpi2CmTEKSAId_Object = MibTableColumn
docsIetfBpi2CmTEKSAId = _DocsIetfBpi2CmTEKSAId_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 1),
    _DocsIetfBpi2CmTEKSAId_Type()
)
docsIetfBpi2CmTEKSAId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKSAId.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKSAId.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.12.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKSAId.setDescription("The value of this object is the DOCSIS Security Association ID (SAID).")
_DocsIetfBpi2CmTEKSAType_Type = DocsBpkmSAType
_DocsIetfBpi2CmTEKSAType_Object = MibTableColumn
docsIetfBpi2CmTEKSAType = _DocsIetfBpi2CmTEKSAType_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 2),
    _DocsIetfBpi2CmTEKSAType_Type()
)
docsIetfBpi2CmTEKSAType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKSAType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKSAType.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 2.1.3.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKSAType.setDescription("The value of this object is the type of security association.")
_DocsIetfBpi2CmTEKDataEncryptAlg_Type = DocsBpkmDataEncryptAlg
_DocsIetfBpi2CmTEKDataEncryptAlg_Object = MibTableColumn
docsIetfBpi2CmTEKDataEncryptAlg = _DocsIetfBpi2CmTEKDataEncryptAlg_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 3),
    _DocsIetfBpi2CmTEKDataEncryptAlg_Type()
)
docsIetfBpi2CmTEKDataEncryptAlg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKDataEncryptAlg.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKDataEncryptAlg.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.20.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKDataEncryptAlg.setDescription("The value of this object is the data encryption algorithm for this SAID.")
_DocsIetfBpi2CmTEKDataAuthentAlg_Type = DocsBpkmDataAuthentAlg
_DocsIetfBpi2CmTEKDataAuthentAlg_Object = MibTableColumn
docsIetfBpi2CmTEKDataAuthentAlg = _DocsIetfBpi2CmTEKDataAuthentAlg_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 4),
    _DocsIetfBpi2CmTEKDataAuthentAlg_Type()
)
docsIetfBpi2CmTEKDataAuthentAlg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKDataAuthentAlg.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKDataAuthentAlg.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.20.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKDataAuthentAlg.setDescription("The value of this object is the data authentication algorithm for this SAID.")


class _DocsIetfBpi2CmTEKState_Type(Integer32):
    """Custom type docsIetfBpi2CmTEKState based on Integer32"""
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
        *(("start", 1),
          ("opWait", 2),
          ("opReauthWait", 3),
          ("operational", 4),
          ("rekeyWait", 5),
          ("rekeyReauthWait", 6))
    )


_DocsIetfBpi2CmTEKState_Type.__name__ = "Integer32"
_DocsIetfBpi2CmTEKState_Object = MibTableColumn
docsIetfBpi2CmTEKState = _DocsIetfBpi2CmTEKState_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 5),
    _DocsIetfBpi2CmTEKState_Type()
)
docsIetfBpi2CmTEKState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKState.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKState.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.1.3.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKState.setDescription("The value of this object is the state of the indicated TEK FSM. The start(1) state indicates that FSM is in its initial state.")


class _DocsIetfBpi2CmTEKKeySequenceNumber_Type(Integer32):
    """Custom type docsIetfBpi2CmTEKKeySequenceNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_DocsIetfBpi2CmTEKKeySequenceNumber_Type.__name__ = "Integer32"
_DocsIetfBpi2CmTEKKeySequenceNumber_Object = MibTableColumn
docsIetfBpi2CmTEKKeySequenceNumber = _DocsIetfBpi2CmTEKKeySequenceNumber_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 6),
    _DocsIetfBpi2CmTEKKeySequenceNumber_Type()
)
docsIetfBpi2CmTEKKeySequenceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeySequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeySequenceNumber.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.2.10 and 4.2.2.13.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeySequenceNumber.setDescription("The value of this object is the most recent TEK key sequence number for this TEK FSM.")
_DocsIetfBpi2CmTEKExpiresOld_Type = DateAndTime
_DocsIetfBpi2CmTEKExpiresOld_Object = MibTableColumn
docsIetfBpi2CmTEKExpiresOld = _DocsIetfBpi2CmTEKExpiresOld_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 7),
    _DocsIetfBpi2CmTEKExpiresOld_Type()
)
docsIetfBpi2CmTEKExpiresOld.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKExpiresOld.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKExpiresOld.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.5 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKExpiresOld.setDescription("The value of this object is the actual clock time for expiration of the immediate predecessor of the most recent TEK for this FSM. If this FSM has only one TEK, then the value is the time of activation of this FSM.")
_DocsIetfBpi2CmTEKExpiresNew_Type = DateAndTime
_DocsIetfBpi2CmTEKExpiresNew_Object = MibTableColumn
docsIetfBpi2CmTEKExpiresNew = _DocsIetfBpi2CmTEKExpiresNew_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 8),
    _DocsIetfBpi2CmTEKExpiresNew_Type()
)
docsIetfBpi2CmTEKExpiresNew.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKExpiresNew.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKExpiresNew.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.5 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKExpiresNew.setDescription("The value of this object is the actual clock time for expiration of the most recent TEK for this FSM.")
_DocsIetfBpi2CmTEKKeyRequests_Type = Counter32
_DocsIetfBpi2CmTEKKeyRequests_Object = MibTableColumn
docsIetfBpi2CmTEKKeyRequests = _DocsIetfBpi2CmTEKKeyRequests_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 9),
    _DocsIetfBpi2CmTEKKeyRequests_Type()
)
docsIetfBpi2CmTEKKeyRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRequests.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.4.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRequests.setDescription("The value of this object is the count of times the CM has transmitted a Key Request message. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmTEKKeyReplies_Type = Counter32
_DocsIetfBpi2CmTEKKeyReplies_Object = MibTableColumn
docsIetfBpi2CmTEKKeyReplies = _DocsIetfBpi2CmTEKKeyReplies_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 10),
    _DocsIetfBpi2CmTEKKeyReplies_Type()
)
docsIetfBpi2CmTEKKeyReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyReplies.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.5.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyReplies.setDescription("The value of this object is the count of times the CM has received a Key Reply message, including a message whose authentication failed. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmTEKKeyRejects_Type = Counter32
_DocsIetfBpi2CmTEKKeyRejects_Object = MibTableColumn
docsIetfBpi2CmTEKKeyRejects = _DocsIetfBpi2CmTEKKeyRejects_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 11),
    _DocsIetfBpi2CmTEKKeyRejects_Type()
)
docsIetfBpi2CmTEKKeyRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRejects.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRejects.setDescription("The value of this object is the count of times the CM has received a Key Reject message, including a message whose authentication failed. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmTEKInvalids_Type = Counter32
_DocsIetfBpi2CmTEKInvalids_Object = MibTableColumn
docsIetfBpi2CmTEKInvalids = _DocsIetfBpi2CmTEKInvalids_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 12),
    _DocsIetfBpi2CmTEKInvalids_Type()
)
docsIetfBpi2CmTEKInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKInvalids.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKInvalids.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.8.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKInvalids.setDescription("The value of this object is the count of times the CM has received a TEK Invalid message, including a message whose authentication failed. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmTEKAuthPends_Type = Counter32
_DocsIetfBpi2CmTEKAuthPends_Object = MibTableColumn
docsIetfBpi2CmTEKAuthPends = _DocsIetfBpi2CmTEKAuthPends_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 13),
    _DocsIetfBpi2CmTEKAuthPends_Type()
)
docsIetfBpi2CmTEKAuthPends.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKAuthPends.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKAuthPends.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.1.3.3.3.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKAuthPends.setDescription("The value of this object is the count of times an Authorization Pending (Auth Pend) event occurred in this FSM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")


class _DocsIetfBpi2CmTEKKeyRejectErrorCode_Type(Integer32):
    """Custom type docsIetfBpi2CmTEKKeyRejectErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("unauthorizedSaid", 4))
    )


_DocsIetfBpi2CmTEKKeyRejectErrorCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CmTEKKeyRejectErrorCode_Object = MibTableColumn
docsIetfBpi2CmTEKKeyRejectErrorCode = _DocsIetfBpi2CmTEKKeyRejectErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 14),
    _DocsIetfBpi2CmTEKKeyRejectErrorCode_Type()
)
docsIetfBpi2CmTEKKeyRejectErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRejectErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRejectErrorCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.1.2.6 and 4.2.2.15.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRejectErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent Key Reject message received by the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Key Reject message has been received since registration.")


class _DocsIetfBpi2CmTEKKeyRejectErrorString_Type(SnmpAdminString):
    """Custom type docsIetfBpi2CmTEKKeyRejectErrorString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsIetfBpi2CmTEKKeyRejectErrorString_Type.__name__ = "SnmpAdminString"
_DocsIetfBpi2CmTEKKeyRejectErrorString_Object = MibTableColumn
docsIetfBpi2CmTEKKeyRejectErrorString = _DocsIetfBpi2CmTEKKeyRejectErrorString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 15),
    _DocsIetfBpi2CmTEKKeyRejectErrorString_Type()
)
docsIetfBpi2CmTEKKeyRejectErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRejectErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRejectErrorString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.1.2.6 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKKeyRejectErrorString.setDescription("The value of this object is the text string in most recent Key Reject message received by the CM. This is a zero length string if no Key Reject message has been received since registration.")


class _DocsIetfBpi2CmTEKInvalidErrorCode_Type(Integer32):
    """Custom type docsIetfBpi2CmTEKInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              6)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("invalidKeySequence", 6))
    )


_DocsIetfBpi2CmTEKInvalidErrorCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CmTEKInvalidErrorCode_Object = MibTableColumn
docsIetfBpi2CmTEKInvalidErrorCode = _DocsIetfBpi2CmTEKInvalidErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 16),
    _DocsIetfBpi2CmTEKInvalidErrorCode_Type()
)
docsIetfBpi2CmTEKInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKInvalidErrorCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.1.2.8 and 4.2.2.15.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKInvalidErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent TEK Invalid message received by the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no TEK Invalid message has been received since registration.")


class _DocsIetfBpi2CmTEKInvalidErrorString_Type(SnmpAdminString):
    """Custom type docsIetfBpi2CmTEKInvalidErrorString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsIetfBpi2CmTEKInvalidErrorString_Type.__name__ = "SnmpAdminString"
_DocsIetfBpi2CmTEKInvalidErrorString_Object = MibTableColumn
docsIetfBpi2CmTEKInvalidErrorString = _DocsIetfBpi2CmTEKInvalidErrorString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 2, 1, 17),
    _DocsIetfBpi2CmTEKInvalidErrorString_Type()
)
docsIetfBpi2CmTEKInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKInvalidErrorString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.1.2.8 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmTEKInvalidErrorString.setDescription("The value of this object is the text string in most recent TEK Invalid message received by the CM. This is a zero length string if no TEK Invalid message has been received since registration.")
_DocsIetfBpi2CmMulticastObjects_ObjectIdentity = ObjectIdentity
docsIetfBpi2CmMulticastObjects = _DocsIetfBpi2CmMulticastObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3)
)
_DocsIetfBpi2CmIpMulticastMapTable_Object = MibTable
docsIetfBpi2CmIpMulticastMapTable = _DocsIetfBpi2CmIpMulticastMapTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastMapTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastMapTable.setDescription("This table maps multicast IP addresses to SAIDs per CM MAC Interface. It is intended to map multicast IP addresses associated with SA MAP Request messages.")
_DocsIetfBpi2CmIpMulticastMapEntry_Object = MibTableRow
docsIetfBpi2CmIpMulticastMapEntry = _DocsIetfBpi2CmIpMulticastMapEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1)
)
docsIetfBpi2CmIpMulticastMapEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmIpMulticastIndex"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastMapEntry.setDescription("Each entry contains objects describing the mapping of one multicast IP address to one SAID, as well as associated state, message counters, and error information. An entry may be removed from this table upon the reception of an SA Map Reject.")


class _DocsIetfBpi2CmIpMulticastIndex_Type(Unsigned32):
    """Custom type docsIetfBpi2CmIpMulticastIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIetfBpi2CmIpMulticastIndex_Type.__name__ = "Unsigned32"
_DocsIetfBpi2CmIpMulticastIndex_Object = MibTableColumn
docsIetfBpi2CmIpMulticastIndex = _DocsIetfBpi2CmIpMulticastIndex_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1, 1),
    _DocsIetfBpi2CmIpMulticastIndex_Type()
)
docsIetfBpi2CmIpMulticastIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastIndex.setDescription("The index of this row.")
_DocsIetfBpi2CmIpMulticastAddressType_Type = InetAddressType
_DocsIetfBpi2CmIpMulticastAddressType_Object = MibTableColumn
docsIetfBpi2CmIpMulticastAddressType = _DocsIetfBpi2CmIpMulticastAddressType_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1, 2),
    _DocsIetfBpi2CmIpMulticastAddressType_Type()
)
docsIetfBpi2CmIpMulticastAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastAddressType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastAddressType.setDescription("The type of internet address for docsIetfBpi2CmIpMulticastAddress.")
_DocsIetfBpi2CmIpMulticastAddress_Type = InetAddress
_DocsIetfBpi2CmIpMulticastAddress_Object = MibTableColumn
docsIetfBpi2CmIpMulticastAddress = _DocsIetfBpi2CmIpMulticastAddress_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1, 3),
    _DocsIetfBpi2CmIpMulticastAddress_Type()
)
docsIetfBpi2CmIpMulticastAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastAddress.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 5.4.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastAddress.setDescription("This object represents the IP multicast address to be mapped. The type of this address is determined by the value of the docsIetfBpi2CmIpMulticastAddressType object.")
_DocsIetfBpi2CmIpMulticastSAId_Type = DocsSAIdOrZero
_DocsIetfBpi2CmIpMulticastSAId_Object = MibTableColumn
docsIetfBpi2CmIpMulticastSAId = _DocsIetfBpi2CmIpMulticastSAId_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1, 4),
    _DocsIetfBpi2CmIpMulticastSAId_Type()
)
docsIetfBpi2CmIpMulticastSAId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAId.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAId.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.12.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAId.setDescription("This object represents the SAID to which the IP multicast address has been mapped. If no SA Map Reply has been received for the IP address, this object should have the value 0.")


class _DocsIetfBpi2CmIpMulticastSAMapState_Type(Integer32):
    """Custom type docsIetfBpi2CmIpMulticastSAMapState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("start", 1),
          ("mapWait", 2),
          ("mapped", 3))
    )


_DocsIetfBpi2CmIpMulticastSAMapState_Type.__name__ = "Integer32"
_DocsIetfBpi2CmIpMulticastSAMapState_Object = MibTableColumn
docsIetfBpi2CmIpMulticastSAMapState = _DocsIetfBpi2CmIpMulticastSAMapState_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1, 5),
    _DocsIetfBpi2CmIpMulticastSAMapState_Type()
)
docsIetfBpi2CmIpMulticastSAMapState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapState.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapState.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 5.3.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapState.setDescription("The value of this object is the state of the SA Mapping FSM for this IP.")
_DocsIetfBpi2CmIpMulticastSAMapRequests_Type = Counter32
_DocsIetfBpi2CmIpMulticastSAMapRequests_Object = MibTableColumn
docsIetfBpi2CmIpMulticastSAMapRequests = _DocsIetfBpi2CmIpMulticastSAMapRequests_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1, 6),
    _DocsIetfBpi2CmIpMulticastSAMapRequests_Type()
)
docsIetfBpi2CmIpMulticastSAMapRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRequests.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.10.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRequests.setDescription("The value of this object is the count of times the CM has transmitted an SA Map Request message for this IP. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmIpMulticastSAMapReplies_Type = Counter32
_DocsIetfBpi2CmIpMulticastSAMapReplies_Object = MibTableColumn
docsIetfBpi2CmIpMulticastSAMapReplies = _DocsIetfBpi2CmIpMulticastSAMapReplies_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1, 7),
    _DocsIetfBpi2CmIpMulticastSAMapReplies_Type()
)
docsIetfBpi2CmIpMulticastSAMapReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapReplies.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.11.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapReplies.setDescription("The value of this object is the count of times the CM has received an SA Map Reply message for this IP. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmIpMulticastSAMapRejects_Type = Counter32
_DocsIetfBpi2CmIpMulticastSAMapRejects_Object = MibTableColumn
docsIetfBpi2CmIpMulticastSAMapRejects = _DocsIetfBpi2CmIpMulticastSAMapRejects_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1, 8),
    _DocsIetfBpi2CmIpMulticastSAMapRejects_Type()
)
docsIetfBpi2CmIpMulticastSAMapRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRejects.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.12.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRejects.setDescription("The value of this object is the count of times the CM has received an SA MAP Reject message for this IP. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")


class _DocsIetfBpi2CmIpMulticastSAMapRejectErrorCode_Type(Integer32):
    """Custom type docsIetfBpi2CmIpMulticastSAMapRejectErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("noAuthForRequestedDSFlow", 9),
          ("dsFlowNotMappedToSA", 10))
    )


_DocsIetfBpi2CmIpMulticastSAMapRejectErrorCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CmIpMulticastSAMapRejectErrorCode_Object = MibTableColumn
docsIetfBpi2CmIpMulticastSAMapRejectErrorCode = _DocsIetfBpi2CmIpMulticastSAMapRejectErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1, 9),
    _DocsIetfBpi2CmIpMulticastSAMapRejectErrorCode_Type()
)
docsIetfBpi2CmIpMulticastSAMapRejectErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRejectErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRejectErrorCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.12 and 4.2.2.15.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRejectErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in the most recent SA Map Reject message sent in response to an SA Map Request for This IP. It has the value none(1) if no SA MAP Reject message has been received since entry creation.")


class _DocsIetfBpi2CmIpMulticastSAMapRejectErrorString_Type(SnmpAdminString):
    """Custom type docsIetfBpi2CmIpMulticastSAMapRejectErrorString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsIetfBpi2CmIpMulticastSAMapRejectErrorString_Type.__name__ = "SnmpAdminString"
_DocsIetfBpi2CmIpMulticastSAMapRejectErrorString_Object = MibTableColumn
docsIetfBpi2CmIpMulticastSAMapRejectErrorString = _DocsIetfBpi2CmIpMulticastSAMapRejectErrorString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 3, 1, 1, 10),
    _DocsIetfBpi2CmIpMulticastSAMapRejectErrorString_Type()
)
docsIetfBpi2CmIpMulticastSAMapRejectErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRejectErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRejectErrorString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.12 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmIpMulticastSAMapRejectErrorString.setDescription("The value of this object is the text string in the most recent SA Map Reject message sent in response to an SA Map Request for this IP. It is a zero length string if no SA Map Reject message has been received since entry creation.")
_DocsIetfBpi2CmCertObjects_ObjectIdentity = ObjectIdentity
docsIetfBpi2CmCertObjects = _DocsIetfBpi2CmCertObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 4)
)
_DocsIetfBpi2CmDeviceCertTable_Object = MibTable
docsIetfBpi2CmDeviceCertTable = _DocsIetfBpi2CmDeviceCertTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmDeviceCertTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmDeviceCertTable.setDescription("This table describes the Baseline Privacy Plus device certificates for each CM MAC interface.")
_DocsIetfBpi2CmDeviceCertEntry_Object = MibTableRow
docsIetfBpi2CmDeviceCertEntry = _DocsIetfBpi2CmDeviceCertEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 4, 1, 1)
)
docsIetfBpi2CmDeviceCertEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmDeviceCertEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmDeviceCertEntry.setDescription("Each entry contains the device certificates of one CM MAC interface. An entry in this table exists for each ifEntry with an ifType of docsCableMaclayer(127).")
_DocsIetfBpi2CmDeviceCmCert_Type = DocsX509ASN1DEREncodedCertificate
_DocsIetfBpi2CmDeviceCmCert_Object = MibTableColumn
docsIetfBpi2CmDeviceCmCert = _DocsIetfBpi2CmDeviceCmCert_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 4, 1, 1, 1),
    _DocsIetfBpi2CmDeviceCmCert_Type()
)
docsIetfBpi2CmDeviceCmCert.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CmDeviceCmCert.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmDeviceCmCert.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmDeviceCmCert.setDescription("The X509 DER-encoded cable modem certificate. Note: This object can be set only when the value is the zero-length OCTET STRING, otherwise an error 'inconsistentValue' is returned. Once the object contains the certificate, its access MUST be read-only and persists after re-initialization of the managed system.")
_DocsIetfBpi2CmDeviceManufCert_Type = DocsX509ASN1DEREncodedCertificate
_DocsIetfBpi2CmDeviceManufCert_Object = MibTableColumn
docsIetfBpi2CmDeviceManufCert = _DocsIetfBpi2CmDeviceManufCert_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 4, 1, 1, 2),
    _DocsIetfBpi2CmDeviceManufCert_Type()
)
docsIetfBpi2CmDeviceManufCert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmDeviceManufCert.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmDeviceManufCert.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmDeviceManufCert.setDescription("The X509 DER-encoded manufacturer certificate which signed the cable modem certificate.")
_DocsIetfBpi2CmCryptoSuiteTable_Object = MibTable
docsIetfBpi2CmCryptoSuiteTable = _DocsIetfBpi2CmCryptoSuiteTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 5)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteTable.setDescription("This table describes the Baseline Privacy Plus cryptographic suite capabilities for each CM MAC interface.")
_DocsIetfBpi2CmCryptoSuiteEntry_Object = MibTableRow
docsIetfBpi2CmCryptoSuiteEntry = _DocsIetfBpi2CmCryptoSuiteEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 5, 1)
)
docsIetfBpi2CmCryptoSuiteEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmCryptoSuiteIndex"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteEntry.setDescription("Each entry contains a cryptographic suite pair which this CM MAC supports.")


class _DocsIetfBpi2CmCryptoSuiteIndex_Type(Unsigned32):
    """Custom type docsIetfBpi2CmCryptoSuiteIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_DocsIetfBpi2CmCryptoSuiteIndex_Type.__name__ = "Unsigned32"
_DocsIetfBpi2CmCryptoSuiteIndex_Object = MibTableColumn
docsIetfBpi2CmCryptoSuiteIndex = _DocsIetfBpi2CmCryptoSuiteIndex_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 5, 1, 1),
    _DocsIetfBpi2CmCryptoSuiteIndex_Type()
)
docsIetfBpi2CmCryptoSuiteIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteIndex.setDescription("The index for a cryptographic suite row.")
_DocsIetfBpi2CmCryptoSuiteDataEncryptAlg_Type = DocsBpkmDataEncryptAlg
_DocsIetfBpi2CmCryptoSuiteDataEncryptAlg_Object = MibTableColumn
docsIetfBpi2CmCryptoSuiteDataEncryptAlg = _DocsIetfBpi2CmCryptoSuiteDataEncryptAlg_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 5, 1, 2),
    _DocsIetfBpi2CmCryptoSuiteDataEncryptAlg_Type()
)
docsIetfBpi2CmCryptoSuiteDataEncryptAlg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteDataEncryptAlg.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteDataEncryptAlg.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.20.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteDataEncryptAlg.setDescription("The value of this object is the data encryption algorithm for this cryptographic suite capability.")
_DocsIetfBpi2CmCryptoSuiteDataAuthentAlg_Type = DocsBpkmDataAuthentAlg
_DocsIetfBpi2CmCryptoSuiteDataAuthentAlg_Object = MibTableColumn
docsIetfBpi2CmCryptoSuiteDataAuthentAlg = _DocsIetfBpi2CmCryptoSuiteDataAuthentAlg_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 1, 5, 1, 3),
    _DocsIetfBpi2CmCryptoSuiteDataAuthentAlg_Type()
)
docsIetfBpi2CmCryptoSuiteDataAuthentAlg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteDataAuthentAlg.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteDataAuthentAlg.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.20.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmCryptoSuiteDataAuthentAlg.setDescription("The value of this object is the data authentication algorithm for this cryptographic suite capability.")
_DocsIetfBpi2CmtsObjects_ObjectIdentity = ObjectIdentity
docsIetfBpi2CmtsObjects = _DocsIetfBpi2CmtsObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2)
)
_DocsIetfBpi2CmtsBaseTable_Object = MibTable
docsIetfBpi2CmtsBaseTable = _DocsIetfBpi2CmtsBaseTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsBaseTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsBaseTable.setDescription("This table describes the basic Baseline Privacy attributes of each CMTS MAC interface.")
_DocsIetfBpi2CmtsBaseEntry_Object = MibTableRow
docsIetfBpi2CmtsBaseEntry = _DocsIetfBpi2CmtsBaseEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1)
)
docsIetfBpi2CmtsBaseEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsBaseEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsBaseEntry.setDescription("Each entry contains objects describing attributes of one CMTS MAC interface. An entry in this table exists for each ifEntry with an ifType of docsCableMaclayer(127).")


class _DocsIetfBpi2CmtsDefaultAuthLifetime_Type(Integer32):
    """Custom type docsIetfBpi2CmtsDefaultAuthLifetime based on Integer32"""
    defaultValue = 604800

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6048000),
    )


_DocsIetfBpi2CmtsDefaultAuthLifetime_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsDefaultAuthLifetime_Object = MibTableColumn
docsIetfBpi2CmtsDefaultAuthLifetime = _DocsIetfBpi2CmtsDefaultAuthLifetime_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 1),
    _DocsIetfBpi2CmtsDefaultAuthLifetime_Type()
)
docsIetfBpi2CmtsDefaultAuthLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultAuthLifetime.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultAuthLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultAuthLifetime.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultAuthLifetime.setDescription("The value of this object is the default lifetime, in seconds, the CMTS assigns to a new authorization key. This object value persist after re-initialization of the managed system.")


class _DocsIetfBpi2CmtsDefaultTEKLifetime_Type(Integer32):
    """Custom type docsIetfBpi2CmtsDefaultTEKLifetime based on Integer32"""
    defaultValue = 43200

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 604800),
    )


_DocsIetfBpi2CmtsDefaultTEKLifetime_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsDefaultTEKLifetime_Object = MibTableColumn
docsIetfBpi2CmtsDefaultTEKLifetime = _DocsIetfBpi2CmtsDefaultTEKLifetime_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 2),
    _DocsIetfBpi2CmtsDefaultTEKLifetime_Type()
)
docsIetfBpi2CmtsDefaultTEKLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultTEKLifetime.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultTEKLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultTEKLifetime.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Appendix A.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultTEKLifetime.setDescription("The value of this object is the default lifetime, in seconds, the CMTS assigns to a new Traffic Encryption Key (TEK). This object value persist after re-initialization of the managed system.")


class _DocsIetfBpi2CmtsDefaultSelfSignedManufCertTrust_Type(Integer32):
    """Custom type docsIetfBpi2CmtsDefaultSelfSignedManufCertTrust based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("trusted", 1),
          ("untrusted", 2))
    )


_DocsIetfBpi2CmtsDefaultSelfSignedManufCertTrust_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsDefaultSelfSignedManufCertTrust_Object = MibTableColumn
docsIetfBpi2CmtsDefaultSelfSignedManufCertTrust = _DocsIetfBpi2CmtsDefaultSelfSignedManufCertTrust_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 3),
    _DocsIetfBpi2CmtsDefaultSelfSignedManufCertTrust_Type()
)
docsIetfBpi2CmtsDefaultSelfSignedManufCertTrust.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultSelfSignedManufCertTrust.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultSelfSignedManufCertTrust.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.4.1")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsDefaultSelfSignedManufCertTrust.setDescription("This object determines the default trust of self-signed manufacturer certificate entries, contained in docsIetfBpi2CmtsCACertTable, created after setting this object. This object needs not to persist after re-initialization of the managed system.")
_DocsIetfBpi2CmtsCheckCertValidityPeriods_Type = TruthValue
_DocsIetfBpi2CmtsCheckCertValidityPeriods_Object = MibTableColumn
docsIetfBpi2CmtsCheckCertValidityPeriods = _DocsIetfBpi2CmtsCheckCertValidityPeriods_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 4),
    _DocsIetfBpi2CmtsCheckCertValidityPeriods_Type()
)
docsIetfBpi2CmtsCheckCertValidityPeriods.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCheckCertValidityPeriods.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCheckCertValidityPeriods.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.4.2")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCheckCertValidityPeriods.setDescription("Setting this object to 'true' causes all chained and root certificates in the chain to have their validity periods checked against the current time of day, when the CMTS receives an Authorization Request from the CM. A 'false' setting causes all certificates in the chain not to have their validity periods checked against the current time of day. This object needs not to persist after re-initialization of the managed system.")
_DocsIetfBpi2CmtsAuthentInfos_Type = Counter32
_DocsIetfBpi2CmtsAuthentInfos_Object = MibTableColumn
docsIetfBpi2CmtsAuthentInfos = _DocsIetfBpi2CmtsAuthentInfos_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 5),
    _DocsIetfBpi2CmtsAuthentInfos_Type()
)
docsIetfBpi2CmtsAuthentInfos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthentInfos.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthentInfos.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthentInfos.setDescription("The value of this object is the count of times the CMTS has received an Authentication Information message from any CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsAuthRequests_Type = Counter32
_DocsIetfBpi2CmtsAuthRequests_Object = MibTableColumn
docsIetfBpi2CmtsAuthRequests = _DocsIetfBpi2CmtsAuthRequests_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 6),
    _DocsIetfBpi2CmtsAuthRequests_Type()
)
docsIetfBpi2CmtsAuthRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRequests.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRequests.setDescription("The value of this object is the count of times the CMTS has received an Authorization Request message from any CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsAuthReplies_Type = Counter32
_DocsIetfBpi2CmtsAuthReplies_Object = MibTableColumn
docsIetfBpi2CmtsAuthReplies = _DocsIetfBpi2CmtsAuthReplies_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 7),
    _DocsIetfBpi2CmtsAuthReplies_Type()
)
docsIetfBpi2CmtsAuthReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthReplies.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthReplies.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Reply message to any CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsAuthRejects_Type = Counter32
_DocsIetfBpi2CmtsAuthRejects_Object = MibTableColumn
docsIetfBpi2CmtsAuthRejects = _DocsIetfBpi2CmtsAuthRejects_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 8),
    _DocsIetfBpi2CmtsAuthRejects_Type()
)
docsIetfBpi2CmtsAuthRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRejects.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.3.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRejects.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Reject message to any CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsAuthInvalids_Type = Counter32
_DocsIetfBpi2CmtsAuthInvalids_Object = MibTableColumn
docsIetfBpi2CmtsAuthInvalids = _DocsIetfBpi2CmtsAuthInvalids_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 9),
    _DocsIetfBpi2CmtsAuthInvalids_Type()
)
docsIetfBpi2CmtsAuthInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthInvalids.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthInvalids.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.7.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthInvalids.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Invalid message to any CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsSAMapRequests_Type = Counter32
_DocsIetfBpi2CmtsSAMapRequests_Object = MibTableColumn
docsIetfBpi2CmtsSAMapRequests = _DocsIetfBpi2CmtsSAMapRequests_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 10),
    _DocsIetfBpi2CmtsSAMapRequests_Type()
)
docsIetfBpi2CmtsSAMapRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsSAMapRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsSAMapRequests.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.10.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsSAMapRequests.setDescription("The value of this object is the count of times the CMTS has received an SA Map Request message from any CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsSAMapReplies_Type = Counter32
_DocsIetfBpi2CmtsSAMapReplies_Object = MibTableColumn
docsIetfBpi2CmtsSAMapReplies = _DocsIetfBpi2CmtsSAMapReplies_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 11),
    _DocsIetfBpi2CmtsSAMapReplies_Type()
)
docsIetfBpi2CmtsSAMapReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsSAMapReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsSAMapReplies.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.11.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsSAMapReplies.setDescription("The value of this object is the count of times the CMTS has transmitted an SA Map Reply message to any CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsSAMapRejects_Type = Counter32
_DocsIetfBpi2CmtsSAMapRejects_Object = MibTableColumn
docsIetfBpi2CmtsSAMapRejects = _DocsIetfBpi2CmtsSAMapRejects_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 1, 1, 12),
    _DocsIetfBpi2CmtsSAMapRejects_Type()
)
docsIetfBpi2CmtsSAMapRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsSAMapRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsSAMapRejects.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.12.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsSAMapRejects.setDescription("The value of this object is the count of times the CMTS has transmitted an SA Map Reject message to any CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsAuthTable_Object = MibTable
docsIetfBpi2CmtsAuthTable = _DocsIetfBpi2CmtsAuthTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthTable.setDescription("This table describes the attributes of each CM authorization association. The CMTS maintains one authorization association with each Baseline Privacy- enabled CM, registered on each CMTS MAC interface, regardless of whether the CM is authorized or rejected.")
_DocsIetfBpi2CmtsAuthEntry_Object = MibTableRow
docsIetfBpi2CmtsAuthEntry = _DocsIetfBpi2CmtsAuthEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1)
)
docsIetfBpi2CmtsAuthEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmMacAddress"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthEntry.setDescription("Each entry contains objects describing attributes of one authorization association. The CMTS MUST create one entry per CM per MAC interface, based on the receipt of an Authorization Request message, and MUST not delete the entry until the CM loses registration.")
_DocsIetfBpi2CmtsAuthCmMacAddress_Type = MacAddress
_DocsIetfBpi2CmtsAuthCmMacAddress_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmMacAddress = _DocsIetfBpi2CmtsAuthCmMacAddress_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 1),
    _DocsIetfBpi2CmtsAuthCmMacAddress_Type()
)
docsIetfBpi2CmtsAuthCmMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmMacAddress.setDescription("The value of this object is the physical address of the CM to which the authorization association applies.")


class _DocsIetfBpi2CmtsAuthCmBpiVersion_Type(Integer32):
    """Custom type docsIetfBpi2CmtsAuthCmBpiVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("bpi", 0),
          ("bpiPlus", 1))
    )


_DocsIetfBpi2CmtsAuthCmBpiVersion_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsAuthCmBpiVersion_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmBpiVersion = _DocsIetfBpi2CmtsAuthCmBpiVersion_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 2),
    _DocsIetfBpi2CmtsAuthCmBpiVersion_Type()
)
docsIetfBpi2CmtsAuthCmBpiVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmBpiVersion.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmBpiVersion.setReference("DOCSIS Baseline Privacy Plus Interface Specification Section 4.2.2.22; ANSI/SCTE 22-2 2002(formerly DSS 02-03) Data-Over-Cable Service Interface Specification DOCSIS 1.0 Baseline Privacy Interface (BPI)")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmBpiVersion.setDescription("The value of this object is the version of Baseline Privacy for which this CM has registered. The value 'bpiplus' represents the value of BPI-Version Attribute of the Baseline Privacy Key Management BPKM attribute BPI-Version (1). The value 'bpi' is used to represent the CM registered using DOCSIS 1.0 Baseline Privacy.")


class _DocsIetfBpi2CmtsAuthCmPublicKey_Type(OctetString):
    """Custom type docsIetfBpi2CmtsAuthCmPublicKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 524),
    )


_DocsIetfBpi2CmtsAuthCmPublicKey_Type.__name__ = "OctetString"
_DocsIetfBpi2CmtsAuthCmPublicKey_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmPublicKey = _DocsIetfBpi2CmtsAuthCmPublicKey_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 3),
    _DocsIetfBpi2CmtsAuthCmPublicKey_Type()
)
docsIetfBpi2CmtsAuthCmPublicKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmPublicKey.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmPublicKey.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.4.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmPublicKey.setDescription("The value of this object is a DER-encoded RSAPublicKey ASN.1 type string, as defined in the RSA Encryption Standard (PKCS #1), corresponding to the public key of the CM. This is the zero-length OCTET STRING if the CMTS does not retain the public key.")


class _DocsIetfBpi2CmtsAuthCmKeySequenceNumber_Type(Integer32):
    """Custom type docsIetfBpi2CmtsAuthCmKeySequenceNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_DocsIetfBpi2CmtsAuthCmKeySequenceNumber_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsAuthCmKeySequenceNumber_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmKeySequenceNumber = _DocsIetfBpi2CmtsAuthCmKeySequenceNumber_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 4),
    _DocsIetfBpi2CmtsAuthCmKeySequenceNumber_Type()
)
docsIetfBpi2CmtsAuthCmKeySequenceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmKeySequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmKeySequenceNumber.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.2 and 4.2.2.10.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmKeySequenceNumber.setDescription("The value of this object is the most recent authorization key sequence number for this CM.")
_DocsIetfBpi2CmtsAuthCmExpiresOld_Type = DateAndTime
_DocsIetfBpi2CmtsAuthCmExpiresOld_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmExpiresOld = _DocsIetfBpi2CmtsAuthCmExpiresOld_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 5),
    _DocsIetfBpi2CmtsAuthCmExpiresOld_Type()
)
docsIetfBpi2CmtsAuthCmExpiresOld.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmExpiresOld.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmExpiresOld.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.2 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmExpiresOld.setDescription("The value of this object is the actual clock time for expiration of the immediate predecessor of the most recent authorization key for this FSM. If this FSM has only one authorization key, then the value is the time of activation of this FSM. Note: This object has no meaning for CMs running in BPI mode, therefore this object is not instantiated for entries associated to those CMs.")
_DocsIetfBpi2CmtsAuthCmExpiresNew_Type = DateAndTime
_DocsIetfBpi2CmtsAuthCmExpiresNew_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmExpiresNew = _DocsIetfBpi2CmtsAuthCmExpiresNew_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 6),
    _DocsIetfBpi2CmtsAuthCmExpiresNew_Type()
)
docsIetfBpi2CmtsAuthCmExpiresNew.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmExpiresNew.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmExpiresNew.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.2 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmExpiresNew.setDescription("The value of this object is the actual clock time for expiration of the most recent authorization key for this FSM.")


class _DocsIetfBpi2CmtsAuthCmLifetime_Type(Integer32):
    """Custom type docsIetfBpi2CmtsAuthCmLifetime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6048000),
    )


_DocsIetfBpi2CmtsAuthCmLifetime_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsAuthCmLifetime_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmLifetime = _DocsIetfBpi2CmtsAuthCmLifetime_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 7),
    _DocsIetfBpi2CmtsAuthCmLifetime_Type()
)
docsIetfBpi2CmtsAuthCmLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmLifetime.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmLifetime.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.2 and Appendix A.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmLifetime.setDescription("The value of this object is the lifetime, in seconds, the CMTS assigns to an authorization key for this CM.")


class _DocsIetfBpi2CmtsAuthCmReset_Type(Integer32):
    """Custom type docsIetfBpi2CmtsAuthCmReset based on Integer32"""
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
        *(("noResetRequested", 1),
          ("invalidateAuth", 2),
          ("sendAuthInvalid", 3),
          ("invalidateTeks", 4))
    )


_DocsIetfBpi2CmtsAuthCmReset_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsAuthCmReset_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmReset = _DocsIetfBpi2CmtsAuthCmReset_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 8),
    _DocsIetfBpi2CmtsAuthCmReset_Type()
)
docsIetfBpi2CmtsAuthCmReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmReset.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmReset.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.1.2.3.4, 4.1.2.3.5, and 4.1.3.3.5.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmReset.setDescription("Setting this object to invalidateAuth(2) causes the CMTS to invalidate the current CM authorization key(s), but not to transmit an Authorization Invalid message nor to invalidate the primary SAID's TEKs. Setting this object to sendAuthInvalid(3) causes the CMTS to invalidate the current CM authorization key(s), and to transmit an Authorization Invalid message to the CM, but not to invalidate the primary SAID's TEKs. Setting this object to invalidateTeks(4) causes the CMTS to invalidate the current CM authorization key(s), to transmit an Authorization Invalid message to the CM, and to invalidate the TEKs associated with this CM's primary SAID. For BPI mode, substitute all of the CM's unicast TEK(s) for the primary SAID's TEKs in the previous paragraph. Reading this object returns the most recently set value of this object, or returns noResetRequested(1) if the object has not been set since entry creation.")
_DocsIetfBpi2CmtsAuthCmInfos_Type = Counter32
_DocsIetfBpi2CmtsAuthCmInfos_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmInfos = _DocsIetfBpi2CmtsAuthCmInfos_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 9),
    _DocsIetfBpi2CmtsAuthCmInfos_Type()
)
docsIetfBpi2CmtsAuthCmInfos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmInfos.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmInfos.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmInfos.setDescription("The value of this object is the count of times the CMTS has received an Authentication Information message from this CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsAuthCmRequests_Type = Counter32
_DocsIetfBpi2CmtsAuthCmRequests_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmRequests = _DocsIetfBpi2CmtsAuthCmRequests_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 10),
    _DocsIetfBpi2CmtsAuthCmRequests_Type()
)
docsIetfBpi2CmtsAuthCmRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmRequests.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmRequests.setDescription("The value of this object is the count of times the CMTS has received an Authorization Request message from this CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsAuthCmReplies_Type = Counter32
_DocsIetfBpi2CmtsAuthCmReplies_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmReplies = _DocsIetfBpi2CmtsAuthCmReplies_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 11),
    _DocsIetfBpi2CmtsAuthCmReplies_Type()
)
docsIetfBpi2CmtsAuthCmReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmReplies.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmReplies.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Reply message to this CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsAuthCmRejects_Type = Counter32
_DocsIetfBpi2CmtsAuthCmRejects_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmRejects = _DocsIetfBpi2CmtsAuthCmRejects_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 12),
    _DocsIetfBpi2CmtsAuthCmRejects_Type()
)
docsIetfBpi2CmtsAuthCmRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmRejects.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.3.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmRejects.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Reject message to this CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsAuthCmInvalids_Type = Counter32
_DocsIetfBpi2CmtsAuthCmInvalids_Object = MibTableColumn
docsIetfBpi2CmtsAuthCmInvalids = _DocsIetfBpi2CmtsAuthCmInvalids_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 13),
    _DocsIetfBpi2CmtsAuthCmInvalids_Type()
)
docsIetfBpi2CmtsAuthCmInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmInvalids.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmInvalids.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.7.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCmInvalids.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Invalid message to this CM. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")


class _DocsIetfBpi2CmtsAuthRejectErrorCode_Type(Integer32):
    """Custom type docsIetfBpi2CmtsAuthRejectErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              8,
              11)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("unauthorizedCm", 3),
          ("unauthorizedSaid", 4),
          ("permanentAuthorizationFailure", 8),
          ("timeOfDayNotAcquired", 11))
    )


_DocsIetfBpi2CmtsAuthRejectErrorCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsAuthRejectErrorCode_Object = MibTableColumn
docsIetfBpi2CmtsAuthRejectErrorCode = _DocsIetfBpi2CmtsAuthRejectErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 14),
    _DocsIetfBpi2CmtsAuthRejectErrorCode_Type()
)
docsIetfBpi2CmtsAuthRejectErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRejectErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRejectErrorCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.3 and 4.2.2.15.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRejectErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent Authorization Reject message transmitted to the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Authorization Reject message has been transmitted to the CM, since entry creation.")


class _DocsIetfBpi2CmtsAuthRejectErrorString_Type(SnmpAdminString):
    """Custom type docsIetfBpi2CmtsAuthRejectErrorString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsIetfBpi2CmtsAuthRejectErrorString_Type.__name__ = "SnmpAdminString"
_DocsIetfBpi2CmtsAuthRejectErrorString_Object = MibTableColumn
docsIetfBpi2CmtsAuthRejectErrorString = _DocsIetfBpi2CmtsAuthRejectErrorString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 15),
    _DocsIetfBpi2CmtsAuthRejectErrorString_Type()
)
docsIetfBpi2CmtsAuthRejectErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRejectErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRejectErrorString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.3 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthRejectErrorString.setDescription("The value of this object is the text string in most recent Authorization Reject message transmitted to the CM. This is a zero length string if no Authorization Reject message has been transmitted to the CM, since entry creation.")


class _DocsIetfBpi2CmtsAuthInvalidErrorCode_Type(Integer32):
    """Custom type docsIetfBpi2CmtsAuthInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("unauthorizedCm", 3),
          ("unsolicited", 5),
          ("invalidKeySequence", 6),
          ("keyRequestAuthenticationFailure", 7))
    )


_DocsIetfBpi2CmtsAuthInvalidErrorCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsAuthInvalidErrorCode_Object = MibTableColumn
docsIetfBpi2CmtsAuthInvalidErrorCode = _DocsIetfBpi2CmtsAuthInvalidErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 16),
    _DocsIetfBpi2CmtsAuthInvalidErrorCode_Type()
)
docsIetfBpi2CmtsAuthInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthInvalidErrorCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.7 and 4.2.2.15.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthInvalidErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent Authorization Invalid message transmitted to the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Authorization Invalid message has been transmitted to the CM since entry creation.")


class _DocsIetfBpi2CmtsAuthInvalidErrorString_Type(SnmpAdminString):
    """Custom type docsIetfBpi2CmtsAuthInvalidErrorString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsIetfBpi2CmtsAuthInvalidErrorString_Type.__name__ = "SnmpAdminString"
_DocsIetfBpi2CmtsAuthInvalidErrorString_Object = MibTableColumn
docsIetfBpi2CmtsAuthInvalidErrorString = _DocsIetfBpi2CmtsAuthInvalidErrorString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 17),
    _DocsIetfBpi2CmtsAuthInvalidErrorString_Type()
)
docsIetfBpi2CmtsAuthInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthInvalidErrorString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.7 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthInvalidErrorString.setDescription("The value of this object is the text string in most recent Authorization Invalid message transmitted to the CM. This is a zero length string if no Authorization Invalid message has been transmitted to the CM since entry creation.")
_DocsIetfBpi2CmtsAuthPrimarySAId_Type = DocsSAIdOrZero
_DocsIetfBpi2CmtsAuthPrimarySAId_Object = MibTableColumn
docsIetfBpi2CmtsAuthPrimarySAId = _DocsIetfBpi2CmtsAuthPrimarySAId_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 18),
    _DocsIetfBpi2CmtsAuthPrimarySAId_Type()
)
docsIetfBpi2CmtsAuthPrimarySAId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthPrimarySAId.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthPrimarySAId.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 2.1.3.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthPrimarySAId.setDescription("The value of this object is the Primary Security Association identifier. For BPI mode, the value must be any unicast SID.")


class _DocsIetfBpi2CmtsAuthBpkmCmCertValid_Type(Integer32):
    """Custom type docsIetfBpi2CmtsAuthBpkmCmCertValid based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("validCmChained", 1),
          ("validCmTrusted", 2),
          ("invalidCmUntrusted", 3),
          ("invalidCAUntrusted", 4),
          ("invalidCmOther", 5),
          ("invalidCAOther", 6),
          ("invalidCmRevoked", 7),
          ("invalidCARevoked", 8))
    )


_DocsIetfBpi2CmtsAuthBpkmCmCertValid_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsAuthBpkmCmCertValid_Object = MibTableColumn
docsIetfBpi2CmtsAuthBpkmCmCertValid = _DocsIetfBpi2CmtsAuthBpkmCmCertValid_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 19),
    _DocsIetfBpi2CmtsAuthBpkmCmCertValid_Type()
)
docsIetfBpi2CmtsAuthBpkmCmCertValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthBpkmCmCertValid.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthBpkmCmCertValid.setReference("DOCSIS Security Specification CM-SP-SECv3.0-I08-080522, Certificate Revocation section.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthBpkmCmCertValid.setDescription("Contains the reason why a CM's certificate is deemed valid or invalid. Return unknown(0) if the CM is running BPI mode. ValidCmChained(1) means the certificate is valid because it chains to a valid certificate. ValidCmTrusted(2) means the certificate is valid because it has been provisioned (in the docsIetfBpi2CmtsProvisionedCmCert table) to be trusted. InvalidCmUntrusted(3) means the certificate is invalid because it has been provisioned (in the docsIetfBpi2CmtsProvisionedCmCert table) to be untrusted. InvalidCAUntrusted(4) means the certificate is invalid because it chains to an untrusted certificate. InvalidCmOther(5) and InvalidCAOther(6) refer to errors in parsing, validity periods, etc, which are attributable to the CM certificate or its chain respectively; additional information may be found in docsIetfBpi2AuthRejectErrorString for these types of errors. InvalidCmRevoked(7) means the certificate is invalid as it was marked as revoked. InvalidCARevoked(8) means the CA certificate is invalid as it was marked as revoked.")
_DocsIetfBpi2CmtsAuthBpkmCmCert_Type = DocsX509ASN1DEREncodedCertificate
_DocsIetfBpi2CmtsAuthBpkmCmCert_Object = MibTableColumn
docsIetfBpi2CmtsAuthBpkmCmCert = _DocsIetfBpi2CmtsAuthBpkmCmCert_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 20),
    _DocsIetfBpi2CmtsAuthBpkmCmCert_Type()
)
docsIetfBpi2CmtsAuthBpkmCmCert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthBpkmCmCert.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthBpkmCmCert.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthBpkmCmCert.setDescription("The X509 CM Certificate sent as part of a BPKM Authorization Request. Note: The zero-length OCTET STRING must be returned if the Entire certificate is not retained in the CMTS.")


class _DocsIetfBpi2CmtsAuthCACertIndexPtr_Type(Unsigned32):
    """Custom type docsIetfBpi2CmtsAuthCACertIndexPtr based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DocsIetfBpi2CmtsAuthCACertIndexPtr_Type.__name__ = "Unsigned32"
_DocsIetfBpi2CmtsAuthCACertIndexPtr_Object = MibTableColumn
docsIetfBpi2CmtsAuthCACertIndexPtr = _DocsIetfBpi2CmtsAuthCACertIndexPtr_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 2, 1, 21),
    _DocsIetfBpi2CmtsAuthCACertIndexPtr_Type()
)
docsIetfBpi2CmtsAuthCACertIndexPtr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCACertIndexPtr.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCACertIndexPtr.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsAuthCACertIndexPtr.setDescription("A row index into docsIetfBpi2CmtsCACertTable. Returns the index in docsIetfBpi2CmtsCACertTable which CA certificate this CM is chained to. A value of 0 means it could not be found or not applicable.")
_DocsIetfBpi2CmtsTEKTable_Object = MibTable
docsIetfBpi2CmtsTEKTable = _DocsIetfBpi2CmtsTEKTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKTable.setDescription("This table describes the attributes of each Traffic Encryption Key (TEK) association. The CMTS Maintains one TEK association per SAID on each CMTS MAC interface.")
_DocsIetfBpi2CmtsTEKEntry_Object = MibTableRow
docsIetfBpi2CmtsTEKEntry = _DocsIetfBpi2CmtsTEKEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1)
)
docsIetfBpi2CmtsTEKEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKSAId"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKEntry.setDescription("Each entry contains objects describing attributes of one TEK association on a particular CMTS MAC interface. The CMTS MUST create one entry per SAID per MAC interface, based on the receipt of a Key Request message, and MUST not delete the entry before the CM authorization for the SAID permanently expires.")
_DocsIetfBpi2CmtsTEKSAId_Type = DocsSAId
_DocsIetfBpi2CmtsTEKSAId_Object = MibTableColumn
docsIetfBpi2CmtsTEKSAId = _DocsIetfBpi2CmtsTEKSAId_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 1),
    _DocsIetfBpi2CmtsTEKSAId_Type()
)
docsIetfBpi2CmtsTEKSAId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKSAId.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKSAId.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.12.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKSAId.setDescription("The value of this object is the DOCSIS Security Association ID (SAID).")
_DocsIetfBpi2CmtsTEKSAType_Type = DocsBpkmSAType
_DocsIetfBpi2CmtsTEKSAType_Object = MibTableColumn
docsIetfBpi2CmtsTEKSAType = _DocsIetfBpi2CmtsTEKSAType_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 2),
    _DocsIetfBpi2CmtsTEKSAType_Type()
)
docsIetfBpi2CmtsTEKSAType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKSAType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKSAType.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 2.1.3.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKSAType.setDescription("The value of this object is the type of security association. 'dynamic' does not apply to CMs running in BPI mode. Unicast BPI TEKs must utilize the 'primary' encoding and multicast BPI TEKs must utilize the 'static' encoding.")
_DocsIetfBpi2CmtsTEKDataEncryptAlg_Type = DocsBpkmDataEncryptAlg
_DocsIetfBpi2CmtsTEKDataEncryptAlg_Object = MibTableColumn
docsIetfBpi2CmtsTEKDataEncryptAlg = _DocsIetfBpi2CmtsTEKDataEncryptAlg_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 3),
    _DocsIetfBpi2CmtsTEKDataEncryptAlg_Type()
)
docsIetfBpi2CmtsTEKDataEncryptAlg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKDataEncryptAlg.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKDataEncryptAlg.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.20.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKDataEncryptAlg.setDescription("The value of this object is the data encryption algorithm for this SAID.")
_DocsIetfBpi2CmtsTEKDataAuthentAlg_Type = DocsBpkmDataAuthentAlg
_DocsIetfBpi2CmtsTEKDataAuthentAlg_Object = MibTableColumn
docsIetfBpi2CmtsTEKDataAuthentAlg = _DocsIetfBpi2CmtsTEKDataAuthentAlg_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 4),
    _DocsIetfBpi2CmtsTEKDataAuthentAlg_Type()
)
docsIetfBpi2CmtsTEKDataAuthentAlg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKDataAuthentAlg.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKDataAuthentAlg.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.20.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKDataAuthentAlg.setDescription("The value of this object is the data authentication algorithm for this SAID.")


class _DocsIetfBpi2CmtsTEKLifetime_Type(Integer32):
    """Custom type docsIetfBpi2CmtsTEKLifetime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 604800),
    )


_DocsIetfBpi2CmtsTEKLifetime_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsTEKLifetime_Object = MibTableColumn
docsIetfBpi2CmtsTEKLifetime = _DocsIetfBpi2CmtsTEKLifetime_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 5),
    _DocsIetfBpi2CmtsTEKLifetime_Type()
)
docsIetfBpi2CmtsTEKLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKLifetime.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKLifetime.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.5 and Appendix A.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKLifetime.setDescription("The value of this object is the lifetime, in seconds, the CMTS assigns to keys for this TEK association.")


class _DocsIetfBpi2CmtsTEKKeySequenceNumber_Type(Integer32):
    """Custom type docsIetfBpi2CmtsTEKKeySequenceNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_DocsIetfBpi2CmtsTEKKeySequenceNumber_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsTEKKeySequenceNumber_Object = MibTableColumn
docsIetfBpi2CmtsTEKKeySequenceNumber = _DocsIetfBpi2CmtsTEKKeySequenceNumber_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 6),
    _DocsIetfBpi2CmtsTEKKeySequenceNumber_Type()
)
docsIetfBpi2CmtsTEKKeySequenceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKKeySequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKKeySequenceNumber.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.2.10 and 4.2.2.13.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKKeySequenceNumber.setDescription("The value of this object is the most recent TEK key sequence number for this SAID.")
_DocsIetfBpi2CmtsTEKExpiresOld_Type = DateAndTime
_DocsIetfBpi2CmtsTEKExpiresOld_Object = MibTableColumn
docsIetfBpi2CmtsTEKExpiresOld = _DocsIetfBpi2CmtsTEKExpiresOld_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 7),
    _DocsIetfBpi2CmtsTEKExpiresOld_Type()
)
docsIetfBpi2CmtsTEKExpiresOld.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKExpiresOld.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKExpiresOld.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.5 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKExpiresOld.setDescription("The value of this object is the actual clock time for expiration of the immediate predecessor of the most recent TEK for this FSM. If this FSM has only one TEK, then the value is the time of activation of this FSM.")
_DocsIetfBpi2CmtsTEKExpiresNew_Type = DateAndTime
_DocsIetfBpi2CmtsTEKExpiresNew_Object = MibTableColumn
docsIetfBpi2CmtsTEKExpiresNew = _DocsIetfBpi2CmtsTEKExpiresNew_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 8),
    _DocsIetfBpi2CmtsTEKExpiresNew_Type()
)
docsIetfBpi2CmtsTEKExpiresNew.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKExpiresNew.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKExpiresNew.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.5 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKExpiresNew.setDescription("The value of this object is the actual clock time for expiration of the most recent TEK for this FSM.")
_DocsIetfBpi2CmtsTEKReset_Type = TruthValue
_DocsIetfBpi2CmtsTEKReset_Object = MibTableColumn
docsIetfBpi2CmtsTEKReset = _DocsIetfBpi2CmtsTEKReset_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 9),
    _DocsIetfBpi2CmtsTEKReset_Type()
)
docsIetfBpi2CmtsTEKReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKReset.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKReset.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.1.3.3.5.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKReset.setDescription("Setting this object to 'true' causes the CMTS to invalidate all currently active TEK(s) and to generate new TEK(s) for the associated SAID; the CMTS MAY also generate unsolicited TEK Invalid message(s), to optimize the TEK synchronization between the CMTS and the CM(s). Reading this object always returns FALSE.")
_DocsIetfBpi2CmtsKeyRequests_Type = Counter32
_DocsIetfBpi2CmtsKeyRequests_Object = MibTableColumn
docsIetfBpi2CmtsKeyRequests = _DocsIetfBpi2CmtsKeyRequests_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 10),
    _DocsIetfBpi2CmtsKeyRequests_Type()
)
docsIetfBpi2CmtsKeyRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRequests.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.4.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRequests.setDescription("The value of this object is the count of times the CMTS has received a Key Request message. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsKeyReplies_Type = Counter32
_DocsIetfBpi2CmtsKeyReplies_Object = MibTableColumn
docsIetfBpi2CmtsKeyReplies = _DocsIetfBpi2CmtsKeyReplies_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 11),
    _DocsIetfBpi2CmtsKeyReplies_Type()
)
docsIetfBpi2CmtsKeyReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyReplies.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.5.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyReplies.setDescription("The value of this object is the count of times the CMTS has transmitted a Key Reply message. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsKeyRejects_Type = Counter32
_DocsIetfBpi2CmtsKeyRejects_Object = MibTableColumn
docsIetfBpi2CmtsKeyRejects = _DocsIetfBpi2CmtsKeyRejects_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 12),
    _DocsIetfBpi2CmtsKeyRejects_Type()
)
docsIetfBpi2CmtsKeyRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRejects.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRejects.setDescription("The value of this object is the count of times the CMTS has transmitted a Key Reject message. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsTEKInvalids_Type = Counter32
_DocsIetfBpi2CmtsTEKInvalids_Object = MibTableColumn
docsIetfBpi2CmtsTEKInvalids = _DocsIetfBpi2CmtsTEKInvalids_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 13),
    _DocsIetfBpi2CmtsTEKInvalids_Type()
)
docsIetfBpi2CmtsTEKInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKInvalids.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKInvalids.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.8.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKInvalids.setDescription("The value of this object is the count of times the CMTS has transmitted a TEK Invalid message. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")


class _DocsIetfBpi2CmtsKeyRejectErrorCode_Type(Integer32):
    """Custom type docsIetfBpi2CmtsKeyRejectErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("unauthorizedSaid", 4))
    )


_DocsIetfBpi2CmtsKeyRejectErrorCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsKeyRejectErrorCode_Object = MibTableColumn
docsIetfBpi2CmtsKeyRejectErrorCode = _DocsIetfBpi2CmtsKeyRejectErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 14),
    _DocsIetfBpi2CmtsKeyRejectErrorCode_Type()
)
docsIetfBpi2CmtsKeyRejectErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRejectErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRejectErrorCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.6 and 4.2.2.15.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRejectErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in the most recent Key Reject message sent in response to a Key Request for this SAID. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Key Reject message has been received since registration.")


class _DocsIetfBpi2CmtsKeyRejectErrorString_Type(SnmpAdminString):
    """Custom type docsIetfBpi2CmtsKeyRejectErrorString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsIetfBpi2CmtsKeyRejectErrorString_Type.__name__ = "SnmpAdminString"
_DocsIetfBpi2CmtsKeyRejectErrorString_Object = MibTableColumn
docsIetfBpi2CmtsKeyRejectErrorString = _DocsIetfBpi2CmtsKeyRejectErrorString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 15),
    _DocsIetfBpi2CmtsKeyRejectErrorString_Type()
)
docsIetfBpi2CmtsKeyRejectErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRejectErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRejectErrorString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.6 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsKeyRejectErrorString.setDescription("The value of this object is the text string in the most recent Key Reject message sent in response to a Key Request for this SAID. This is a zero length string if no Key Reject message has been received since registration.")


class _DocsIetfBpi2CmtsTEKInvalidErrorCode_Type(Integer32):
    """Custom type docsIetfBpi2CmtsTEKInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              6)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("invalidKeySequence", 6))
    )


_DocsIetfBpi2CmtsTEKInvalidErrorCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsTEKInvalidErrorCode_Object = MibTableColumn
docsIetfBpi2CmtsTEKInvalidErrorCode = _DocsIetfBpi2CmtsTEKInvalidErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 16),
    _DocsIetfBpi2CmtsTEKInvalidErrorCode_Type()
)
docsIetfBpi2CmtsTEKInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKInvalidErrorCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.8 and 4.2.2.15.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKInvalidErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in the most recent TEK Invalid message sent in association with this SAID. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no TEK Invalid message has been received since registration.")


class _DocsIetfBpi2CmtsTEKInvalidErrorString_Type(SnmpAdminString):
    """Custom type docsIetfBpi2CmtsTEKInvalidErrorString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsIetfBpi2CmtsTEKInvalidErrorString_Type.__name__ = "SnmpAdminString"
_DocsIetfBpi2CmtsTEKInvalidErrorString_Object = MibTableColumn
docsIetfBpi2CmtsTEKInvalidErrorString = _DocsIetfBpi2CmtsTEKInvalidErrorString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 3, 1, 17),
    _DocsIetfBpi2CmtsTEKInvalidErrorString_Type()
)
docsIetfBpi2CmtsTEKInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKInvalidErrorString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.8 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsTEKInvalidErrorString.setDescription("The value of this object is the text string in the most recent TEK Invalid message sent in association with this SAID. This is a zero length string if no TEK Invalid message has been received since registration.")
_DocsIetfBpi2CmtsMulticastObjects_ObjectIdentity = ObjectIdentity
docsIetfBpi2CmtsMulticastObjects = _DocsIetfBpi2CmtsMulticastObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4)
)
_DocsIetfBpi2CmtsIpMulticastMapTable_Object = MibTable
docsIetfBpi2CmtsIpMulticastMapTable = _DocsIetfBpi2CmtsIpMulticastMapTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastMapTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastMapTable.setDescription("This table maps multicast IP addresses to SAIDs. If a multicast IP address is mapped by multiple rows in the table, the row with the lowest docsIetfBpi2CmtsIpMulticastIndex must be utilized for the mapping.")
_DocsIetfBpi2CmtsIpMulticastMapEntry_Object = MibTableRow
docsIetfBpi2CmtsIpMulticastMapEntry = _DocsIetfBpi2CmtsIpMulticastMapEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1)
)
docsIetfBpi2CmtsIpMulticastMapEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastIndex"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastMapEntry.setDescription("Each entry contains objects describing the mapping of a set of multicast IP address and mask to one SAID associated to a CMTS MAC Interface, as well as associated message counters and error information.")


class _DocsIetfBpi2CmtsIpMulticastIndex_Type(Unsigned32):
    """Custom type docsIetfBpi2CmtsIpMulticastIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIetfBpi2CmtsIpMulticastIndex_Type.__name__ = "Unsigned32"
_DocsIetfBpi2CmtsIpMulticastIndex_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastIndex = _DocsIetfBpi2CmtsIpMulticastIndex_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 1),
    _DocsIetfBpi2CmtsIpMulticastIndex_Type()
)
docsIetfBpi2CmtsIpMulticastIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastIndex.setDescription("The index of this row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")


class _DocsIetfBpi2CmtsIpMulticastAddressType_Type(InetAddressType):
    """Custom type docsIetfBpi2CmtsIpMulticastAddressType based on InetAddressType"""
    defaultValue = 1


_DocsIetfBpi2CmtsIpMulticastAddressType_Type.__name__ = "InetAddressType"
_DocsIetfBpi2CmtsIpMulticastAddressType_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastAddressType = _DocsIetfBpi2CmtsIpMulticastAddressType_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 2),
    _DocsIetfBpi2CmtsIpMulticastAddressType_Type()
)
docsIetfBpi2CmtsIpMulticastAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastAddressType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastAddressType.setDescription("The type of internet address for docsIetfBpi2CmtsIpMulticastAddress and docsIetfBpi2CmtsIpMulticastMask.")
_DocsIetfBpi2CmtsIpMulticastAddress_Type = InetAddress
_DocsIetfBpi2CmtsIpMulticastAddress_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastAddress = _DocsIetfBpi2CmtsIpMulticastAddress_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 3),
    _DocsIetfBpi2CmtsIpMulticastAddress_Type()
)
docsIetfBpi2CmtsIpMulticastAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastAddress.setDescription("This object represents the IP multicast address to be mapped, in conjunction with docsIetfBpi2CmtsIpMulticastMask. The type of this address is determined by the value of the object docsIetfBpi2CmtsIpMulticastAddressType.")
_DocsIetfBpi2CmtsIpMulticastMask_Type = InetAddress
_DocsIetfBpi2CmtsIpMulticastMask_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastMask = _DocsIetfBpi2CmtsIpMulticastMask_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 4),
    _DocsIetfBpi2CmtsIpMulticastMask_Type()
)
docsIetfBpi2CmtsIpMulticastMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastMask.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastMask.setDescription("This object represents the IP multicast address mask for this row. An IP multicast address matches this row if the logical AND of the address with docsIetfBpi2CmtsIpMulticastMask is identical to the logical AND of docsIetfBpi2CmtsIpMulticastAddr with docsIetfBpi2CmtsIpMulticastMask. The type of this address is determined by the value of the object docsIetfBpi2CmtsIpMulticastAddressType. Note: For IPv6 this object needs not to represent a contiguous netmask, e.g. to associate an SAID to a multicast group matching 'any' multicast scope. The TC InetAddressPrefixLength is not used because it only represents contiguous netmask.")
_DocsIetfBpi2CmtsIpMulticastSAId_Type = DocsSAIdOrZero
_DocsIetfBpi2CmtsIpMulticastSAId_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastSAId = _DocsIetfBpi2CmtsIpMulticastSAId_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 5),
    _DocsIetfBpi2CmtsIpMulticastSAId_Type()
)
docsIetfBpi2CmtsIpMulticastSAId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAId.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAId.setDescription("This object represents the multicast SAID to be used in this IP multicast address mapping entry.")
_DocsIetfBpi2CmtsIpMulticastSAType_Type = DocsBpkmSAType
_DocsIetfBpi2CmtsIpMulticastSAType_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastSAType = _DocsIetfBpi2CmtsIpMulticastSAType_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 6),
    _DocsIetfBpi2CmtsIpMulticastSAType_Type()
)
docsIetfBpi2CmtsIpMulticastSAType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAType.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 2.1.3.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAType.setDescription("The value of this object is the type of security association. 'dynamic' does not apply to CMs running in BPI mode. Unicast BPI TEKs must utilize the 'primary' encoding and multicast BPI TEKs must utilize the 'static' encoding. SNMP created entries set this object by default to 'static' if not set at row creation.")


class _DocsIetfBpi2CmtsIpMulticastDataEncryptAlg_Type(DocsBpkmDataEncryptAlg):
    """Custom type docsIetfBpi2CmtsIpMulticastDataEncryptAlg based on DocsBpkmDataEncryptAlg"""
    defaultValue = 1


_DocsIetfBpi2CmtsIpMulticastDataEncryptAlg_Type.__name__ = "DocsBpkmDataEncryptAlg"
_DocsIetfBpi2CmtsIpMulticastDataEncryptAlg_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastDataEncryptAlg = _DocsIetfBpi2CmtsIpMulticastDataEncryptAlg_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 7),
    _DocsIetfBpi2CmtsIpMulticastDataEncryptAlg_Type()
)
docsIetfBpi2CmtsIpMulticastDataEncryptAlg.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastDataEncryptAlg.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastDataEncryptAlg.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.20.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastDataEncryptAlg.setDescription("The value of this object is the data encryption algorithm for this IP.")


class _DocsIetfBpi2CmtsIpMulticastDataAuthentAlg_Type(DocsBpkmDataAuthentAlg):
    """Custom type docsIetfBpi2CmtsIpMulticastDataAuthentAlg based on DocsBpkmDataAuthentAlg"""
    defaultValue = 0


_DocsIetfBpi2CmtsIpMulticastDataAuthentAlg_Type.__name__ = "DocsBpkmDataAuthentAlg"
_DocsIetfBpi2CmtsIpMulticastDataAuthentAlg_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastDataAuthentAlg = _DocsIetfBpi2CmtsIpMulticastDataAuthentAlg_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 8),
    _DocsIetfBpi2CmtsIpMulticastDataAuthentAlg_Type()
)
docsIetfBpi2CmtsIpMulticastDataAuthentAlg.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastDataAuthentAlg.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastDataAuthentAlg.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.2.20.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastDataAuthentAlg.setDescription("The value of this object is the data authentication algorithm for this IP.")
_DocsIetfBpi2CmtsIpMulticastSAMapRequests_Type = Counter32
_DocsIetfBpi2CmtsIpMulticastSAMapRequests_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastSAMapRequests = _DocsIetfBpi2CmtsIpMulticastSAMapRequests_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 9),
    _DocsIetfBpi2CmtsIpMulticastSAMapRequests_Type()
)
docsIetfBpi2CmtsIpMulticastSAMapRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRequests.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.10.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRequests.setDescription("The value of this object is the count of times the CMTS has received an SA Map Request message for this IP. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsIpMulticastSAMapReplies_Type = Counter32
_DocsIetfBpi2CmtsIpMulticastSAMapReplies_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastSAMapReplies = _DocsIetfBpi2CmtsIpMulticastSAMapReplies_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 10),
    _DocsIetfBpi2CmtsIpMulticastSAMapReplies_Type()
)
docsIetfBpi2CmtsIpMulticastSAMapReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapReplies.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.11.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapReplies.setDescription("The value of this object is the count of times the CMTS has transmitted an SA Map Reply message for this IP. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")
_DocsIetfBpi2CmtsIpMulticastSAMapRejects_Type = Counter32
_DocsIetfBpi2CmtsIpMulticastSAMapRejects_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastSAMapRejects = _DocsIetfBpi2CmtsIpMulticastSAMapRejects_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 11),
    _DocsIetfBpi2CmtsIpMulticastSAMapRejects_Type()
)
docsIetfBpi2CmtsIpMulticastSAMapRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRejects.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 4.2.1.12.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRejects.setDescription("The value of this object is the count of times the CMTS has transmitted an SA Map Reject message for this IP. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ifCounterDiscontinuityTime.")


class _DocsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode_Type(Integer32):
    """Custom type docsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("noAuthForRequestedDSFlow", 9),
          ("dsFlowNotMappedToSA", 10))
    )


_DocsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode = _DocsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 12),
    _DocsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode_Type()
)
docsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.12 and 4.2.2.15.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in the most recent SA Map Reject message sent in response to a SA Map Request for This IP. It has value unknown(2) if the last Error-Code Value was 0, and none(1) if no SA MAP Reject message has been received since entry creation.")


class _DocsIetfBpi2CmtsIpMulticastSAMapRejectErrorString_Type(SnmpAdminString):
    """Custom type docsIetfBpi2CmtsIpMulticastSAMapRejectErrorString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsIetfBpi2CmtsIpMulticastSAMapRejectErrorString_Type.__name__ = "SnmpAdminString"
_DocsIetfBpi2CmtsIpMulticastSAMapRejectErrorString_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastSAMapRejectErrorString = _DocsIetfBpi2CmtsIpMulticastSAMapRejectErrorString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 13),
    _DocsIetfBpi2CmtsIpMulticastSAMapRejectErrorString_Type()
)
docsIetfBpi2CmtsIpMulticastSAMapRejectErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRejectErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRejectErrorString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Sections 4.2.1.12 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastSAMapRejectErrorString.setDescription("The value of this object is the text string in the most recent SA Map Reject message sent in response to an SA Map Request for this IP. It is a zero length string if no SA Map Reject message has been received since entry creation.")
_DocsIetfBpi2CmtsIpMulticastMapControl_Type = RowStatus
_DocsIetfBpi2CmtsIpMulticastMapControl_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastMapControl = _DocsIetfBpi2CmtsIpMulticastMapControl_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 14),
    _DocsIetfBpi2CmtsIpMulticastMapControl_Type()
)
docsIetfBpi2CmtsIpMulticastMapControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastMapControl.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastMapControl.setDescription("This object controls and reflects the IP multicast address mapping entry. There is no restriction on the ability to change values in this row while the row is active. A created row can be set to active only after the Corresponding instances of docsIetfBpi2CmtsIpMulticastAddress, docsIetfBpi2CmtsIpMulticastMask, docsIetfBpi2CmtsIpMulticastSAId and docsIetfBpi2CmtsIpMulticastSAType have all been set.")
_DocsIetfBpi2CmtsIpMulticastMapStorageType_Type = StorageType
_DocsIetfBpi2CmtsIpMulticastMapStorageType_Object = MibTableColumn
docsIetfBpi2CmtsIpMulticastMapStorageType = _DocsIetfBpi2CmtsIpMulticastMapStorageType_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 1, 1, 15),
    _DocsIetfBpi2CmtsIpMulticastMapStorageType_Type()
)
docsIetfBpi2CmtsIpMulticastMapStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastMapStorageType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsIpMulticastMapStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_DocsIetfBpi2CmtsMulticastAuthTable_Object = MibTable
docsIetfBpi2CmtsMulticastAuthTable = _DocsIetfBpi2CmtsMulticastAuthTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 2)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsMulticastAuthTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsMulticastAuthTable.setDescription("This table describes the multicast SAID authorization for each CM on each CMTS MAC interface.")
_DocsIetfBpi2CmtsMulticastAuthEntry_Object = MibTableRow
docsIetfBpi2CmtsMulticastAuthEntry = _DocsIetfBpi2CmtsMulticastAuthEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 2, 1)
)
docsIetfBpi2CmtsMulticastAuthEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsMulticastAuthSAId"),
    (0, "DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsMulticastAuthCmMacAddress"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsMulticastAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsMulticastAuthEntry.setDescription("Each entry contains objects describing the key authorization of one cable modem for one multicast SAID for one CMTS MAC interface. Row entries persist after re-initialization of the managed system.")
_DocsIetfBpi2CmtsMulticastAuthSAId_Type = DocsSAId
_DocsIetfBpi2CmtsMulticastAuthSAId_Object = MibTableColumn
docsIetfBpi2CmtsMulticastAuthSAId = _DocsIetfBpi2CmtsMulticastAuthSAId_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 2, 1, 1),
    _DocsIetfBpi2CmtsMulticastAuthSAId_Type()
)
docsIetfBpi2CmtsMulticastAuthSAId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsMulticastAuthSAId.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsMulticastAuthSAId.setDescription("This object represents the multicast SAID for authorization.")
_DocsIetfBpi2CmtsMulticastAuthCmMacAddress_Type = MacAddress
_DocsIetfBpi2CmtsMulticastAuthCmMacAddress_Object = MibTableColumn
docsIetfBpi2CmtsMulticastAuthCmMacAddress = _DocsIetfBpi2CmtsMulticastAuthCmMacAddress_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 2, 1, 2),
    _DocsIetfBpi2CmtsMulticastAuthCmMacAddress_Type()
)
docsIetfBpi2CmtsMulticastAuthCmMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsMulticastAuthCmMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsMulticastAuthCmMacAddress.setDescription("This object represents the MAC address of the CM to which the multicast SAID authorization applies.")
_DocsIetfBpi2CmtsMulticastAuthControl_Type = RowStatus
_DocsIetfBpi2CmtsMulticastAuthControl_Object = MibTableColumn
docsIetfBpi2CmtsMulticastAuthControl = _DocsIetfBpi2CmtsMulticastAuthControl_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 4, 2, 1, 3),
    _DocsIetfBpi2CmtsMulticastAuthControl_Type()
)
docsIetfBpi2CmtsMulticastAuthControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsMulticastAuthControl.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsMulticastAuthControl.setDescription("The status of this conceptual row for the authorization of multicast SAIDs to CMs. ")
_DocsIetfBpi2CmtsCertObjects_ObjectIdentity = ObjectIdentity
docsIetfBpi2CmtsCertObjects = _DocsIetfBpi2CmtsCertObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5)
)
_DocsIetfBpi2CmtsProvisionedCmCertTable_Object = MibTable
docsIetfBpi2CmtsProvisionedCmCertTable = _DocsIetfBpi2CmtsProvisionedCmCertTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 1)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertTable.setDescription("A table of CM certificate trust entries provisioned to the CMTS. The trust object for a certificate in this table has an overriding effect on the validity object of a certificate in the authorization table, as long as the entire contents of the two certificates are identical.")
_DocsIetfBpi2CmtsProvisionedCmCertEntry_Object = MibTableRow
docsIetfBpi2CmtsProvisionedCmCertEntry = _DocsIetfBpi2CmtsProvisionedCmCertEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 1, 1)
)
docsIetfBpi2CmtsProvisionedCmCertEntry.setIndexNames(
    (0, "DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsProvisionedCmCertMacAddress"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertEntry.setReference("Data-Over-Cable Service Interface Specifications: Operations Support System Interface Specification SP-OSSIv2.0-I05-040407, Section 6.2.14")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertEntry.setDescription("An entry in the CMTS's provisioned CM certificate table. Row entries persist after re-initialization of the managed system.")
_DocsIetfBpi2CmtsProvisionedCmCertMacAddress_Type = MacAddress
_DocsIetfBpi2CmtsProvisionedCmCertMacAddress_Object = MibTableColumn
docsIetfBpi2CmtsProvisionedCmCertMacAddress = _DocsIetfBpi2CmtsProvisionedCmCertMacAddress_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 1, 1, 1),
    _DocsIetfBpi2CmtsProvisionedCmCertMacAddress_Type()
)
docsIetfBpi2CmtsProvisionedCmCertMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertMacAddress.setDescription("The index of this row.")


class _DocsIetfBpi2CmtsProvisionedCmCertTrust_Type(Integer32):
    """Custom type docsIetfBpi2CmtsProvisionedCmCertTrust based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("trusted", 1),
          ("untrusted", 2))
    )


_DocsIetfBpi2CmtsProvisionedCmCertTrust_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsProvisionedCmCertTrust_Object = MibTableColumn
docsIetfBpi2CmtsProvisionedCmCertTrust = _DocsIetfBpi2CmtsProvisionedCmCertTrust_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 1, 1, 2),
    _DocsIetfBpi2CmtsProvisionedCmCertTrust_Type()
)
docsIetfBpi2CmtsProvisionedCmCertTrust.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertTrust.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertTrust.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.4.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertTrust.setDescription("Trust state for the provisioned CM certificate entry. Note: Setting this object need only override the validity of CM certificates sent in future authorization requests; instantaneous effect need not occur.")


class _DocsIetfBpi2CmtsProvisionedCmCertSource_Type(Integer32):
    """Custom type docsIetfBpi2CmtsProvisionedCmCertSource based on Integer32"""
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
        *(("snmp", 1),
          ("configurationFile", 2),
          ("externalDatabase", 3),
          ("other", 4))
    )


_DocsIetfBpi2CmtsProvisionedCmCertSource_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsProvisionedCmCertSource_Object = MibTableColumn
docsIetfBpi2CmtsProvisionedCmCertSource = _DocsIetfBpi2CmtsProvisionedCmCertSource_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 1, 1, 3),
    _DocsIetfBpi2CmtsProvisionedCmCertSource_Type()
)
docsIetfBpi2CmtsProvisionedCmCertSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertSource.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertSource.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.4.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertSource.setDescription("This object indicates how the certificate reached the CMTS. Other(4) means is originated from a source not identified above.")
_DocsIetfBpi2CmtsProvisionedCmCertStatus_Type = RowStatus
_DocsIetfBpi2CmtsProvisionedCmCertStatus_Object = MibTableColumn
docsIetfBpi2CmtsProvisionedCmCertStatus = _DocsIetfBpi2CmtsProvisionedCmCertStatus_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 1, 1, 4),
    _DocsIetfBpi2CmtsProvisionedCmCertStatus_Type()
)
docsIetfBpi2CmtsProvisionedCmCertStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCertStatus.setDescription("The status of this conceptual row. Values in this row cannot be changed while the row is 'active'.")
_DocsIetfBpi2CmtsProvisionedCmCert_Type = DocsX509ASN1DEREncodedCertificate
_DocsIetfBpi2CmtsProvisionedCmCert_Object = MibTableColumn
docsIetfBpi2CmtsProvisionedCmCert = _DocsIetfBpi2CmtsProvisionedCmCert_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 1, 1, 5),
    _DocsIetfBpi2CmtsProvisionedCmCert_Type()
)
docsIetfBpi2CmtsProvisionedCmCert.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCert.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCert.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsProvisionedCmCert.setDescription("An X509 DER-encoded Certificate Authority certificate. Note: The zero-length OCTET STRING must be returned, on reads, if the entire certificate is not retained in the CMTS.")
_DocsIetfBpi2CmtsCACertTable_Object = MibTable
docsIetfBpi2CmtsCACertTable = _DocsIetfBpi2CmtsCACertTable_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2)
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertTable.setDescription("The table of known Certificate Authority certificates acquired by this device.")
_DocsIetfBpi2CmtsCACertEntry_Object = MibTableRow
docsIetfBpi2CmtsCACertEntry = _DocsIetfBpi2CmtsCACertEntry_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2, 1)
)
docsIetfBpi2CmtsCACertEntry.setIndexNames(
    (0, "DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsCACertIndex"),
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertEntry.setReference("Data-Over-Cable Service Interface Specifications: Operations Support System Interface Specification SP-OSSIv2.0-I05-040407, Section 6.2.14")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertEntry.setDescription("A row in the Certificate Authority certificate table. Row entries with trust status 'trusted', 'untrusted', or 'root' persist after re-initialization of the managed system.")


class _DocsIetfBpi2CmtsCACertIndex_Type(Unsigned32):
    """Custom type docsIetfBpi2CmtsCACertIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIetfBpi2CmtsCACertIndex_Type.__name__ = "Unsigned32"
_DocsIetfBpi2CmtsCACertIndex_Object = MibTableColumn
docsIetfBpi2CmtsCACertIndex = _DocsIetfBpi2CmtsCACertIndex_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2, 1, 1),
    _DocsIetfBpi2CmtsCACertIndex_Type()
)
docsIetfBpi2CmtsCACertIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertIndex.setDescription("The index for this row.")
_DocsIetfBpi2CmtsCACertSubject_Type = SnmpAdminString
_DocsIetfBpi2CmtsCACertSubject_Object = MibTableColumn
docsIetfBpi2CmtsCACertSubject = _DocsIetfBpi2CmtsCACertSubject_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2, 1, 2),
    _DocsIetfBpi2CmtsCACertSubject_Type()
)
docsIetfBpi2CmtsCACertSubject.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertSubject.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertSubject.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.2.4")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertSubject.setDescription("The subject name exactly as it is encoded in the X509 certificate. The organizationName portion of the certificate's subject name must be present. All other fields are optional. Any optional field present must be pre pended with <CR> (carriage return, U+000D) <LF> (line feed, U+000A). Ordering of fields present must conform to: organizationName <CR> <LF> countryName <CR> <LF> stateOrProvinceName <CR> <LF> localityName <CR> <LF> organizationalUnitName <CR> <LF> organizationalUnitName=<Manufacturing Location> <CR> <LF> commonName")
_DocsIetfBpi2CmtsCACertIssuer_Type = SnmpAdminString
_DocsIetfBpi2CmtsCACertIssuer_Object = MibTableColumn
docsIetfBpi2CmtsCACertIssuer = _DocsIetfBpi2CmtsCACertIssuer_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2, 1, 3),
    _DocsIetfBpi2CmtsCACertIssuer_Type()
)
docsIetfBpi2CmtsCACertIssuer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertIssuer.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertIssuer.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.2.4")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertIssuer.setDescription("The issuer name exactly as it is encoded in the X509 certificate. The commonName portion of the certificate's issuer name must be present. All other fields are optional. Any optional field present must be pre pended with <CR> (carriage return, U+000D) <LF> (line feed, U+000A). Ordering of fields present must conform to: CommonName <CR><LF> countryName <CR><LF> stateOrProvinceName <CR><LF> localityName <CR><LF> organizationName <CR><LF> organizationalUnitName <CR><LF> organizationalUnitName=<Manufacturing Location>")


class _DocsIetfBpi2CmtsCACertSerialNumber_Type(OctetString):
    """Custom type docsIetfBpi2CmtsCACertSerialNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_DocsIetfBpi2CmtsCACertSerialNumber_Type.__name__ = "OctetString"
_DocsIetfBpi2CmtsCACertSerialNumber_Object = MibTableColumn
docsIetfBpi2CmtsCACertSerialNumber = _DocsIetfBpi2CmtsCACertSerialNumber_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2, 1, 4),
    _DocsIetfBpi2CmtsCACertSerialNumber_Type()
)
docsIetfBpi2CmtsCACertSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertSerialNumber.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.2.2")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertSerialNumber.setDescription("This CA certificate's serial number represented as an octet string.")


class _DocsIetfBpi2CmtsCACertTrust_Type(Integer32):
    """Custom type docsIetfBpi2CmtsCACertTrust based on Integer32"""
    defaultValue = 3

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
        *(("trusted", 1),
          ("untrusted", 2),
          ("chained", 3),
          ("root", 4))
    )


_DocsIetfBpi2CmtsCACertTrust_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsCACertTrust_Object = MibTableColumn
docsIetfBpi2CmtsCACertTrust = _DocsIetfBpi2CmtsCACertTrust_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2, 1, 5),
    _DocsIetfBpi2CmtsCACertTrust_Type()
)
docsIetfBpi2CmtsCACertTrust.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertTrust.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertTrust.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.4.1")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertTrust.setDescription("This object controls the trust status of this certificate. Root certificates must be given root(4) trust; manufacturer certificates must not be given root(4) trust. Trust on root certificates must not change. Note: Setting this object need only affect the validity of CM certificates sent in future authorization requests; instantaneous effect need not occur.")


class _DocsIetfBpi2CmtsCACertSource_Type(Integer32):
    """Custom type docsIetfBpi2CmtsCACertSource based on Integer32"""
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
        *(("snmp", 1),
          ("configurationFile", 2),
          ("externalDatabase", 3),
          ("other", 4),
          ("authentInfo", 5),
          ("compiledIntoCode", 6))
    )


_DocsIetfBpi2CmtsCACertSource_Type.__name__ = "Integer32"
_DocsIetfBpi2CmtsCACertSource_Object = MibTableColumn
docsIetfBpi2CmtsCACertSource = _DocsIetfBpi2CmtsCACertSource_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2, 1, 6),
    _DocsIetfBpi2CmtsCACertSource_Type()
)
docsIetfBpi2CmtsCACertSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertSource.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertSource.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.4.1")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertSource.setDescription("This object indicates how the certificate reached the CMTS. Other(4) means it originated from a source not identified above.")
_DocsIetfBpi2CmtsCACertStatus_Type = RowStatus
_DocsIetfBpi2CmtsCACertStatus_Object = MibTableColumn
docsIetfBpi2CmtsCACertStatus = _DocsIetfBpi2CmtsCACertStatus_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2, 1, 7),
    _DocsIetfBpi2CmtsCACertStatus_Type()
)
docsIetfBpi2CmtsCACertStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertStatus.setDescription("The status of this conceptual row. An attempt to set writable columnar values while this row is active behaves as follows: - Sets to the object docsIetfBpi2CmtsCACertTrust are allowed. - Sets to the object docsIetfBpi2CmtsCACert will return an error inconsistentValue'. A newly create entry cannot be set to active until the value of docsIetfBpi2CmtsCACert is being set.")
_DocsIetfBpi2CmtsCACert_Type = DocsX509ASN1DEREncodedCertificate
_DocsIetfBpi2CmtsCACert_Object = MibTableColumn
docsIetfBpi2CmtsCACert = _DocsIetfBpi2CmtsCACert_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2, 1, 8),
    _DocsIetfBpi2CmtsCACert_Type()
)
docsIetfBpi2CmtsCACert.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACert.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACert.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACert.setDescription("An X509 DER-encoded Certificate Authority certificate. To help identify certificates, either this object or docsIetfBpi2CmtsCACertThumbprint must be returned by a CMTS for self-signed CA certificates. Note: The zero-length OCTET STRING must be returned, on reads, if the entire certificate is not retained in the CMTS.")


class _DocsIetfBpi2CmtsCACertThumbprint_Type(OctetString):
    """Custom type docsIetfBpi2CmtsCACertThumbprint based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(20, 20),
    )
    fixed_length = 20


_DocsIetfBpi2CmtsCACertThumbprint_Type.__name__ = "OctetString"
_DocsIetfBpi2CmtsCACertThumbprint_Object = MibTableColumn
docsIetfBpi2CmtsCACertThumbprint = _DocsIetfBpi2CmtsCACertThumbprint_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 2, 5, 2, 1, 9),
    _DocsIetfBpi2CmtsCACertThumbprint_Type()
)
docsIetfBpi2CmtsCACertThumbprint.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertThumbprint.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertThumbprint.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section 9.4.3")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCACertThumbprint.setDescription("The SHA-1 hash of a CA certificate. To help identify certificates, either this object or docsIetfBpi2CmtsCACert must be returned by a CMTS for self-signed CA certificates. Note: The zero-length OCTET STRING must be returned, on reads, if the CA certificate thumb print is not retained in the CMTS.")
_DocsIetfBpi2CodeDownloadControl_ObjectIdentity = ObjectIdentity
docsIetfBpi2CodeDownloadControl = _DocsIetfBpi2CodeDownloadControl_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 1, 4)
)


class _DocsIetfBpi2CodeDownloadStatusCode_Type(Integer32):
    """Custom type docsIetfBpi2CodeDownloadStatusCode based on Integer32"""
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
        *(("configFileCvcVerified", 1),
          ("configFileCvcRejected", 2),
          ("snmpCvcVerified", 3),
          ("snmpCvcRejected", 4),
          ("codeFileVerified", 5),
          ("codeFileRejected", 6),
          ("other", 7))
    )


_DocsIetfBpi2CodeDownloadStatusCode_Type.__name__ = "Integer32"
_DocsIetfBpi2CodeDownloadStatusCode_Object = MibScalar
docsIetfBpi2CodeDownloadStatusCode = _DocsIetfBpi2CodeDownloadStatusCode_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 4, 1),
    _DocsIetfBpi2CodeDownloadStatusCode_Type()
)
docsIetfBpi2CodeDownloadStatusCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeDownloadStatusCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeDownloadStatusCode.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section D.3.3.2 & D.3.5.1.")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeDownloadStatusCode.setDescription("The value indicates the result of the latest config file CVC verification, SNMP CVC verification, or code file verification.")
_DocsIetfBpi2CodeDownloadStatusString_Type = SnmpAdminString
_DocsIetfBpi2CodeDownloadStatusString_Object = MibScalar
docsIetfBpi2CodeDownloadStatusString = _DocsIetfBpi2CodeDownloadStatusString_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 4, 2),
    _DocsIetfBpi2CodeDownloadStatusString_Type()
)
docsIetfBpi2CodeDownloadStatusString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeDownloadStatusString.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeDownloadStatusString.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section TBD (see D.3.7)")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeDownloadStatusString.setDescription("The value of this object indicates the additional information to the status code. The value will include the error code and error description which will be defined separately.")
_DocsIetfBpi2CodeMfgOrgName_Type = SnmpAdminString
_DocsIetfBpi2CodeMfgOrgName_Object = MibScalar
docsIetfBpi2CodeMfgOrgName = _DocsIetfBpi2CodeMfgOrgName_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 4, 3),
    _DocsIetfBpi2CodeMfgOrgName_Type()
)
docsIetfBpi2CodeMfgOrgName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeMfgOrgName.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeMfgOrgName.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section D.3.2.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeMfgOrgName.setDescription("The value of this object is the device manufacturer's organizationName.")


class _DocsIetfBpi2CodeMfgCodeAccessStart_Type(DateAndTime):
    """Custom type docsIetfBpi2CodeMfgCodeAccessStart based on DateAndTime"""
    subtypeSpec = DateAndTime.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(11, 11),
    )
    fixed_length = 11


_DocsIetfBpi2CodeMfgCodeAccessStart_Type.__name__ = "DateAndTime"
_DocsIetfBpi2CodeMfgCodeAccessStart_Object = MibScalar
docsIetfBpi2CodeMfgCodeAccessStart = _DocsIetfBpi2CodeMfgCodeAccessStart_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 4, 4),
    _DocsIetfBpi2CodeMfgCodeAccessStart_Type()
)
docsIetfBpi2CodeMfgCodeAccessStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeMfgCodeAccessStart.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeMfgCodeAccessStart.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section D.3.2.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeMfgCodeAccessStart.setDescription("The value of this object is the device manufacturer's current codeAccessStart value. This value always be referenced to Greenwich Mean Time (GMT) and the value format must contain TimeZone information (fields 8-10).")


class _DocsIetfBpi2CodeMfgCvcAccessStart_Type(DateAndTime):
    """Custom type docsIetfBpi2CodeMfgCvcAccessStart based on DateAndTime"""
    subtypeSpec = DateAndTime.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(11, 11),
    )
    fixed_length = 11


_DocsIetfBpi2CodeMfgCvcAccessStart_Type.__name__ = "DateAndTime"
_DocsIetfBpi2CodeMfgCvcAccessStart_Object = MibScalar
docsIetfBpi2CodeMfgCvcAccessStart = _DocsIetfBpi2CodeMfgCvcAccessStart_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 4, 5),
    _DocsIetfBpi2CodeMfgCvcAccessStart_Type()
)
docsIetfBpi2CodeMfgCvcAccessStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeMfgCvcAccessStart.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeMfgCvcAccessStart.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section D.3.2.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeMfgCvcAccessStart.setDescription("The value of this object is the device manufacturer's current cvcAccessStart value. This value always be referenced to Greenwich Mean Time (GMT) and the value format must contain TimeZone information (fields 8-10).")
_DocsIetfBpi2CodeCoSignerOrgName_Type = SnmpAdminString
_DocsIetfBpi2CodeCoSignerOrgName_Object = MibScalar
docsIetfBpi2CodeCoSignerOrgName = _DocsIetfBpi2CodeCoSignerOrgName_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 4, 6),
    _DocsIetfBpi2CodeCoSignerOrgName_Type()
)
docsIetfBpi2CodeCoSignerOrgName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCoSignerOrgName.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCoSignerOrgName.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section D.3.2.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCoSignerOrgName.setDescription("The value of this object is the Co-Signer's organizationName. The value is a zero length string if the co-signer is not specified.")


class _DocsIetfBpi2CodeCoSignerCodeAccessStart_Type(DateAndTime):
    """Custom type docsIetfBpi2CodeCoSignerCodeAccessStart based on DateAndTime"""
    subtypeSpec = DateAndTime.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(11, 11),
    )
    fixed_length = 11


_DocsIetfBpi2CodeCoSignerCodeAccessStart_Type.__name__ = "DateAndTime"
_DocsIetfBpi2CodeCoSignerCodeAccessStart_Object = MibScalar
docsIetfBpi2CodeCoSignerCodeAccessStart = _DocsIetfBpi2CodeCoSignerCodeAccessStart_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 4, 7),
    _DocsIetfBpi2CodeCoSignerCodeAccessStart_Type()
)
docsIetfBpi2CodeCoSignerCodeAccessStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCoSignerCodeAccessStart.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCoSignerCodeAccessStart.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section D.3.2.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCoSignerCodeAccessStart.setDescription("The value of this object is the Co-Signer's current codeAccessStart value. This value always be referenced to Greenwich Mean Time (GMT) and the value format must contain TimeZone information (fields 8-10). If docsIetfBpi2CodeCoSignerOrgName is a zero length string, the value of this object is meaningless.")


class _DocsIetfBpi2CodeCoSignerCvcAccessStart_Type(DateAndTime):
    """Custom type docsIetfBpi2CodeCoSignerCvcAccessStart based on DateAndTime"""
    subtypeSpec = DateAndTime.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(11, 11),
    )
    fixed_length = 11


_DocsIetfBpi2CodeCoSignerCvcAccessStart_Type.__name__ = "DateAndTime"
_DocsIetfBpi2CodeCoSignerCvcAccessStart_Object = MibScalar
docsIetfBpi2CodeCoSignerCvcAccessStart = _DocsIetfBpi2CodeCoSignerCvcAccessStart_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 4, 8),
    _DocsIetfBpi2CodeCoSignerCvcAccessStart_Type()
)
docsIetfBpi2CodeCoSignerCvcAccessStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCoSignerCvcAccessStart.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCoSignerCvcAccessStart.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section D.3.2.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCoSignerCvcAccessStart.setDescription("The value of this object is the Co-Signer's current cvcAccessStart value. This value always be referenced to Greenwich Mean Time (GMT) and the value format must contain TimeZone information (fields 8-10). If docsIetfBpi2CodeCoSignerOrgName is a zero length string, the value of this object is meaningless.")
_DocsIetfBpi2CodeCvcUpdate_Type = DocsX509ASN1DEREncodedCertificate
_DocsIetfBpi2CodeCvcUpdate_Object = MibScalar
docsIetfBpi2CodeCvcUpdate = _DocsIetfBpi2CodeCvcUpdate_Object(
    (1, 3, 6, 1, 2, 1, 9999, 1, 4, 9),
    _DocsIetfBpi2CodeCvcUpdate_Type()
)
docsIetfBpi2CodeCvcUpdate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCvcUpdate.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCvcUpdate.setReference("DOCSIS Baseline Privacy Plus Interface Specification, Section D.3.3.2.2.")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeCvcUpdate.setDescription("Setting a CVC to this object triggers the device to verify the CVC and update the cvcAccessStart values, then the content of this object is discarded.. If the device is not enabled to upgrade codefiles, or the CVC verification fails, the CVC will be rejected. Reading this object always returns the zero-length OCTET STRING.")
_DocsIetfBpi2Conformance_ObjectIdentity = ObjectIdentity
docsIetfBpi2Conformance = _DocsIetfBpi2Conformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 2)
)
_DocsIetfBpi2Compliances_ObjectIdentity = ObjectIdentity
docsIetfBpi2Compliances = _DocsIetfBpi2Compliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 2, 1)
)
_DocsIetfBpi2Groups_ObjectIdentity = ObjectIdentity
docsIetfBpi2Groups = _DocsIetfBpi2Groups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 9999, 2, 2)
)

# Managed Objects groups

docsIetfBpi2CmGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 9999, 2, 2, 1)
)
docsIetfBpi2CmGroup.setObjects(
      *(("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmPrivacyEnable"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmPublicKey"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthState"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthKeySequenceNumber"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthExpiresOld"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthExpiresNew"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthReset"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthGraceTime"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKGraceTime"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthWaitTimeout"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmReauthWaitTimeout"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmOpWaitTimeout"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmRekeyWaitTimeout"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthRejectWaitTimeout"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmSAMapWaitTimeout"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmSAMapMaxRetries"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthentInfos"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthRequests"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthReplies"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthRejects"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthInvalids"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthRejectErrorCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthRejectErrorString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthInvalidErrorCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmAuthInvalidErrorString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKSAType"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKDataEncryptAlg"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKDataAuthentAlg"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKState"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKKeySequenceNumber"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKExpiresOld"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKExpiresNew"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKKeyRequests"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKKeyReplies"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKKeyRejects"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKInvalids"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKAuthPends"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKKeyRejectErrorCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKKeyRejectErrorString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKInvalidErrorCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmTEKInvalidErrorString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmIpMulticastAddressType"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmIpMulticastAddress"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmIpMulticastSAId"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmIpMulticastSAMapState"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmIpMulticastSAMapRequests"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmIpMulticastSAMapReplies"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmIpMulticastSAMapRejects"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmIpMulticastSAMapRejectErrorCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmIpMulticastSAMapRejectErrorString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmDeviceCmCert"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmDeviceManufCert"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmCryptoSuiteDataEncryptAlg"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmCryptoSuiteDataAuthentAlg"))
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmGroup.setDescription("This collection of objects provides CM BPI+ status and control.")

docsIetfBpi2CmtsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 9999, 2, 2, 2)
)
docsIetfBpi2CmtsGroup.setObjects(
      *(("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsDefaultAuthLifetime"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsDefaultTEKLifetime"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsDefaultSelfSignedManufCertTrust"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsCheckCertValidityPeriods"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthentInfos"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthRequests"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthReplies"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthRejects"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthInvalids"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsSAMapRequests"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsSAMapReplies"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsSAMapRejects"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmBpiVersion"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmPublicKey"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmKeySequenceNumber"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmExpiresOld"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmExpiresNew"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmLifetime"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmReset"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmInfos"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmRequests"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmReplies"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmRejects"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCmInvalids"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthRejectErrorCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthRejectErrorString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthInvalidErrorCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthInvalidErrorString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthPrimarySAId"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthBpkmCmCertValid"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthBpkmCmCert"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsAuthCACertIndexPtr"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKSAType"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKDataEncryptAlg"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKDataAuthentAlg"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKLifetime"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKKeySequenceNumber"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKExpiresOld"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKExpiresNew"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKReset"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsKeyRequests"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsKeyReplies"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsKeyRejects"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKInvalids"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsKeyRejectErrorCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsKeyRejectErrorString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKInvalidErrorCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsTEKInvalidErrorString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastAddressType"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastAddress"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastMask"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastSAId"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastSAType"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastDataEncryptAlg"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastDataAuthentAlg"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastSAMapRequests"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastSAMapReplies"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastSAMapRejects"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastSAMapRejectErrorString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastMapControl"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsIpMulticastMapStorageType"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsMulticastAuthControl"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsProvisionedCmCertTrust"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsProvisionedCmCertSource"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsProvisionedCmCertStatus"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsProvisionedCmCert"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsCACertSubject"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsCACertIssuer"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsCACertSerialNumber"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsCACertTrust"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsCACertSource"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsCACertStatus"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsCACert"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsCACertThumbprint"))
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsGroup.setDescription("This collection of objects provides CMTS BPI+ status and control.")

docsIetfBpi2CodeDownloadGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 9999, 2, 2, 3)
)
docsIetfBpi2CodeDownloadGroup.setObjects(
      *(("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeDownloadStatusCode"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeDownloadStatusString"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeMfgOrgName"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeMfgCodeAccessStart"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeMfgCvcAccessStart"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeCoSignerOrgName"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeCoSignerCodeAccessStart"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeCoSignerCvcAccessStart"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeCvcUpdate"))
)
if mibBuilder.loadTexts:
    docsIetfBpi2CodeDownloadGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfBpi2CodeDownloadGroup.setDescription("This collection of objects provide authenticated software download support.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsIetfBpi2CmCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 9999, 2, 1, 1)
)
docsIetfBpi2CmCompliance.setObjects(
      *(("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmGroup"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeDownloadGroup"))
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsIetfBpi2CmCompliance.setDescription("This is the compliance statement for CMs which implement the DOCSIS Baseline Privacy Interface Plus.")

docsIetfBpi2CmtsCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 9999, 2, 1, 2)
)
docsIetfBpi2CmtsCompliance.setObjects(
      *(("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CmtsGroup"),
        ("DOCS-IETF-BPI2-MIB", "docsIetfBpi2CodeDownloadGroup"))
)
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsIetfBpi2CmtsCompliance.setDescription("This is the compliance statement for CMTSs which implement the DOCSIS Baseline Privacy Interface Plus.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-IETF-BPI2-MIB",
    **{"DocsX509ASN1DEREncodedCertificate": DocsX509ASN1DEREncodedCertificate,
       "DocsSAId": DocsSAId,
       "DocsSAIdOrZero": DocsSAIdOrZero,
       "DocsBpkmSAType": DocsBpkmSAType,
       "DocsBpkmDataEncryptAlg": DocsBpkmDataEncryptAlg,
       "DocsBpkmDataAuthentAlg": DocsBpkmDataAuthentAlg,
       "docsIetfBpi2MIB": docsIetfBpi2MIB,
       "docsIetfBpi2Notification": docsIetfBpi2Notification,
       "docsIetfBpi2MIBObjects": docsIetfBpi2MIBObjects,
       "docsIetfBpi2CmObjects": docsIetfBpi2CmObjects,
       "docsIetfBpi2CmBaseTable": docsIetfBpi2CmBaseTable,
       "docsIetfBpi2CmBaseEntry": docsIetfBpi2CmBaseEntry,
       "docsIetfBpi2CmPrivacyEnable": docsIetfBpi2CmPrivacyEnable,
       "docsIetfBpi2CmPublicKey": docsIetfBpi2CmPublicKey,
       "docsIetfBpi2CmAuthState": docsIetfBpi2CmAuthState,
       "docsIetfBpi2CmAuthKeySequenceNumber": docsIetfBpi2CmAuthKeySequenceNumber,
       "docsIetfBpi2CmAuthExpiresOld": docsIetfBpi2CmAuthExpiresOld,
       "docsIetfBpi2CmAuthExpiresNew": docsIetfBpi2CmAuthExpiresNew,
       "docsIetfBpi2CmAuthReset": docsIetfBpi2CmAuthReset,
       "docsIetfBpi2CmAuthGraceTime": docsIetfBpi2CmAuthGraceTime,
       "docsIetfBpi2CmTEKGraceTime": docsIetfBpi2CmTEKGraceTime,
       "docsIetfBpi2CmAuthWaitTimeout": docsIetfBpi2CmAuthWaitTimeout,
       "docsIetfBpi2CmReauthWaitTimeout": docsIetfBpi2CmReauthWaitTimeout,
       "docsIetfBpi2CmOpWaitTimeout": docsIetfBpi2CmOpWaitTimeout,
       "docsIetfBpi2CmRekeyWaitTimeout": docsIetfBpi2CmRekeyWaitTimeout,
       "docsIetfBpi2CmAuthRejectWaitTimeout": docsIetfBpi2CmAuthRejectWaitTimeout,
       "docsIetfBpi2CmSAMapWaitTimeout": docsIetfBpi2CmSAMapWaitTimeout,
       "docsIetfBpi2CmSAMapMaxRetries": docsIetfBpi2CmSAMapMaxRetries,
       "docsIetfBpi2CmAuthentInfos": docsIetfBpi2CmAuthentInfos,
       "docsIetfBpi2CmAuthRequests": docsIetfBpi2CmAuthRequests,
       "docsIetfBpi2CmAuthReplies": docsIetfBpi2CmAuthReplies,
       "docsIetfBpi2CmAuthRejects": docsIetfBpi2CmAuthRejects,
       "docsIetfBpi2CmAuthInvalids": docsIetfBpi2CmAuthInvalids,
       "docsIetfBpi2CmAuthRejectErrorCode": docsIetfBpi2CmAuthRejectErrorCode,
       "docsIetfBpi2CmAuthRejectErrorString": docsIetfBpi2CmAuthRejectErrorString,
       "docsIetfBpi2CmAuthInvalidErrorCode": docsIetfBpi2CmAuthInvalidErrorCode,
       "docsIetfBpi2CmAuthInvalidErrorString": docsIetfBpi2CmAuthInvalidErrorString,
       "docsIetfBpi2CmTEKTable": docsIetfBpi2CmTEKTable,
       "docsIetfBpi2CmTEKEntry": docsIetfBpi2CmTEKEntry,
       "docsIetfBpi2CmTEKSAId": docsIetfBpi2CmTEKSAId,
       "docsIetfBpi2CmTEKSAType": docsIetfBpi2CmTEKSAType,
       "docsIetfBpi2CmTEKDataEncryptAlg": docsIetfBpi2CmTEKDataEncryptAlg,
       "docsIetfBpi2CmTEKDataAuthentAlg": docsIetfBpi2CmTEKDataAuthentAlg,
       "docsIetfBpi2CmTEKState": docsIetfBpi2CmTEKState,
       "docsIetfBpi2CmTEKKeySequenceNumber": docsIetfBpi2CmTEKKeySequenceNumber,
       "docsIetfBpi2CmTEKExpiresOld": docsIetfBpi2CmTEKExpiresOld,
       "docsIetfBpi2CmTEKExpiresNew": docsIetfBpi2CmTEKExpiresNew,
       "docsIetfBpi2CmTEKKeyRequests": docsIetfBpi2CmTEKKeyRequests,
       "docsIetfBpi2CmTEKKeyReplies": docsIetfBpi2CmTEKKeyReplies,
       "docsIetfBpi2CmTEKKeyRejects": docsIetfBpi2CmTEKKeyRejects,
       "docsIetfBpi2CmTEKInvalids": docsIetfBpi2CmTEKInvalids,
       "docsIetfBpi2CmTEKAuthPends": docsIetfBpi2CmTEKAuthPends,
       "docsIetfBpi2CmTEKKeyRejectErrorCode": docsIetfBpi2CmTEKKeyRejectErrorCode,
       "docsIetfBpi2CmTEKKeyRejectErrorString": docsIetfBpi2CmTEKKeyRejectErrorString,
       "docsIetfBpi2CmTEKInvalidErrorCode": docsIetfBpi2CmTEKInvalidErrorCode,
       "docsIetfBpi2CmTEKInvalidErrorString": docsIetfBpi2CmTEKInvalidErrorString,
       "docsIetfBpi2CmMulticastObjects": docsIetfBpi2CmMulticastObjects,
       "docsIetfBpi2CmIpMulticastMapTable": docsIetfBpi2CmIpMulticastMapTable,
       "docsIetfBpi2CmIpMulticastMapEntry": docsIetfBpi2CmIpMulticastMapEntry,
       "docsIetfBpi2CmIpMulticastIndex": docsIetfBpi2CmIpMulticastIndex,
       "docsIetfBpi2CmIpMulticastAddressType": docsIetfBpi2CmIpMulticastAddressType,
       "docsIetfBpi2CmIpMulticastAddress": docsIetfBpi2CmIpMulticastAddress,
       "docsIetfBpi2CmIpMulticastSAId": docsIetfBpi2CmIpMulticastSAId,
       "docsIetfBpi2CmIpMulticastSAMapState": docsIetfBpi2CmIpMulticastSAMapState,
       "docsIetfBpi2CmIpMulticastSAMapRequests": docsIetfBpi2CmIpMulticastSAMapRequests,
       "docsIetfBpi2CmIpMulticastSAMapReplies": docsIetfBpi2CmIpMulticastSAMapReplies,
       "docsIetfBpi2CmIpMulticastSAMapRejects": docsIetfBpi2CmIpMulticastSAMapRejects,
       "docsIetfBpi2CmIpMulticastSAMapRejectErrorCode": docsIetfBpi2CmIpMulticastSAMapRejectErrorCode,
       "docsIetfBpi2CmIpMulticastSAMapRejectErrorString": docsIetfBpi2CmIpMulticastSAMapRejectErrorString,
       "docsIetfBpi2CmCertObjects": docsIetfBpi2CmCertObjects,
       "docsIetfBpi2CmDeviceCertTable": docsIetfBpi2CmDeviceCertTable,
       "docsIetfBpi2CmDeviceCertEntry": docsIetfBpi2CmDeviceCertEntry,
       "docsIetfBpi2CmDeviceCmCert": docsIetfBpi2CmDeviceCmCert,
       "docsIetfBpi2CmDeviceManufCert": docsIetfBpi2CmDeviceManufCert,
       "docsIetfBpi2CmCryptoSuiteTable": docsIetfBpi2CmCryptoSuiteTable,
       "docsIetfBpi2CmCryptoSuiteEntry": docsIetfBpi2CmCryptoSuiteEntry,
       "docsIetfBpi2CmCryptoSuiteIndex": docsIetfBpi2CmCryptoSuiteIndex,
       "docsIetfBpi2CmCryptoSuiteDataEncryptAlg": docsIetfBpi2CmCryptoSuiteDataEncryptAlg,
       "docsIetfBpi2CmCryptoSuiteDataAuthentAlg": docsIetfBpi2CmCryptoSuiteDataAuthentAlg,
       "docsIetfBpi2CmtsObjects": docsIetfBpi2CmtsObjects,
       "docsIetfBpi2CmtsBaseTable": docsIetfBpi2CmtsBaseTable,
       "docsIetfBpi2CmtsBaseEntry": docsIetfBpi2CmtsBaseEntry,
       "docsIetfBpi2CmtsDefaultAuthLifetime": docsIetfBpi2CmtsDefaultAuthLifetime,
       "docsIetfBpi2CmtsDefaultTEKLifetime": docsIetfBpi2CmtsDefaultTEKLifetime,
       "docsIetfBpi2CmtsDefaultSelfSignedManufCertTrust": docsIetfBpi2CmtsDefaultSelfSignedManufCertTrust,
       "docsIetfBpi2CmtsCheckCertValidityPeriods": docsIetfBpi2CmtsCheckCertValidityPeriods,
       "docsIetfBpi2CmtsAuthentInfos": docsIetfBpi2CmtsAuthentInfos,
       "docsIetfBpi2CmtsAuthRequests": docsIetfBpi2CmtsAuthRequests,
       "docsIetfBpi2CmtsAuthReplies": docsIetfBpi2CmtsAuthReplies,
       "docsIetfBpi2CmtsAuthRejects": docsIetfBpi2CmtsAuthRejects,
       "docsIetfBpi2CmtsAuthInvalids": docsIetfBpi2CmtsAuthInvalids,
       "docsIetfBpi2CmtsSAMapRequests": docsIetfBpi2CmtsSAMapRequests,
       "docsIetfBpi2CmtsSAMapReplies": docsIetfBpi2CmtsSAMapReplies,
       "docsIetfBpi2CmtsSAMapRejects": docsIetfBpi2CmtsSAMapRejects,
       "docsIetfBpi2CmtsAuthTable": docsIetfBpi2CmtsAuthTable,
       "docsIetfBpi2CmtsAuthEntry": docsIetfBpi2CmtsAuthEntry,
       "docsIetfBpi2CmtsAuthCmMacAddress": docsIetfBpi2CmtsAuthCmMacAddress,
       "docsIetfBpi2CmtsAuthCmBpiVersion": docsIetfBpi2CmtsAuthCmBpiVersion,
       "docsIetfBpi2CmtsAuthCmPublicKey": docsIetfBpi2CmtsAuthCmPublicKey,
       "docsIetfBpi2CmtsAuthCmKeySequenceNumber": docsIetfBpi2CmtsAuthCmKeySequenceNumber,
       "docsIetfBpi2CmtsAuthCmExpiresOld": docsIetfBpi2CmtsAuthCmExpiresOld,
       "docsIetfBpi2CmtsAuthCmExpiresNew": docsIetfBpi2CmtsAuthCmExpiresNew,
       "docsIetfBpi2CmtsAuthCmLifetime": docsIetfBpi2CmtsAuthCmLifetime,
       "docsIetfBpi2CmtsAuthCmReset": docsIetfBpi2CmtsAuthCmReset,
       "docsIetfBpi2CmtsAuthCmInfos": docsIetfBpi2CmtsAuthCmInfos,
       "docsIetfBpi2CmtsAuthCmRequests": docsIetfBpi2CmtsAuthCmRequests,
       "docsIetfBpi2CmtsAuthCmReplies": docsIetfBpi2CmtsAuthCmReplies,
       "docsIetfBpi2CmtsAuthCmRejects": docsIetfBpi2CmtsAuthCmRejects,
       "docsIetfBpi2CmtsAuthCmInvalids": docsIetfBpi2CmtsAuthCmInvalids,
       "docsIetfBpi2CmtsAuthRejectErrorCode": docsIetfBpi2CmtsAuthRejectErrorCode,
       "docsIetfBpi2CmtsAuthRejectErrorString": docsIetfBpi2CmtsAuthRejectErrorString,
       "docsIetfBpi2CmtsAuthInvalidErrorCode": docsIetfBpi2CmtsAuthInvalidErrorCode,
       "docsIetfBpi2CmtsAuthInvalidErrorString": docsIetfBpi2CmtsAuthInvalidErrorString,
       "docsIetfBpi2CmtsAuthPrimarySAId": docsIetfBpi2CmtsAuthPrimarySAId,
       "docsIetfBpi2CmtsAuthBpkmCmCertValid": docsIetfBpi2CmtsAuthBpkmCmCertValid,
       "docsIetfBpi2CmtsAuthBpkmCmCert": docsIetfBpi2CmtsAuthBpkmCmCert,
       "docsIetfBpi2CmtsAuthCACertIndexPtr": docsIetfBpi2CmtsAuthCACertIndexPtr,
       "docsIetfBpi2CmtsTEKTable": docsIetfBpi2CmtsTEKTable,
       "docsIetfBpi2CmtsTEKEntry": docsIetfBpi2CmtsTEKEntry,
       "docsIetfBpi2CmtsTEKSAId": docsIetfBpi2CmtsTEKSAId,
       "docsIetfBpi2CmtsTEKSAType": docsIetfBpi2CmtsTEKSAType,
       "docsIetfBpi2CmtsTEKDataEncryptAlg": docsIetfBpi2CmtsTEKDataEncryptAlg,
       "docsIetfBpi2CmtsTEKDataAuthentAlg": docsIetfBpi2CmtsTEKDataAuthentAlg,
       "docsIetfBpi2CmtsTEKLifetime": docsIetfBpi2CmtsTEKLifetime,
       "docsIetfBpi2CmtsTEKKeySequenceNumber": docsIetfBpi2CmtsTEKKeySequenceNumber,
       "docsIetfBpi2CmtsTEKExpiresOld": docsIetfBpi2CmtsTEKExpiresOld,
       "docsIetfBpi2CmtsTEKExpiresNew": docsIetfBpi2CmtsTEKExpiresNew,
       "docsIetfBpi2CmtsTEKReset": docsIetfBpi2CmtsTEKReset,
       "docsIetfBpi2CmtsKeyRequests": docsIetfBpi2CmtsKeyRequests,
       "docsIetfBpi2CmtsKeyReplies": docsIetfBpi2CmtsKeyReplies,
       "docsIetfBpi2CmtsKeyRejects": docsIetfBpi2CmtsKeyRejects,
       "docsIetfBpi2CmtsTEKInvalids": docsIetfBpi2CmtsTEKInvalids,
       "docsIetfBpi2CmtsKeyRejectErrorCode": docsIetfBpi2CmtsKeyRejectErrorCode,
       "docsIetfBpi2CmtsKeyRejectErrorString": docsIetfBpi2CmtsKeyRejectErrorString,
       "docsIetfBpi2CmtsTEKInvalidErrorCode": docsIetfBpi2CmtsTEKInvalidErrorCode,
       "docsIetfBpi2CmtsTEKInvalidErrorString": docsIetfBpi2CmtsTEKInvalidErrorString,
       "docsIetfBpi2CmtsMulticastObjects": docsIetfBpi2CmtsMulticastObjects,
       "docsIetfBpi2CmtsIpMulticastMapTable": docsIetfBpi2CmtsIpMulticastMapTable,
       "docsIetfBpi2CmtsIpMulticastMapEntry": docsIetfBpi2CmtsIpMulticastMapEntry,
       "docsIetfBpi2CmtsIpMulticastIndex": docsIetfBpi2CmtsIpMulticastIndex,
       "docsIetfBpi2CmtsIpMulticastAddressType": docsIetfBpi2CmtsIpMulticastAddressType,
       "docsIetfBpi2CmtsIpMulticastAddress": docsIetfBpi2CmtsIpMulticastAddress,
       "docsIetfBpi2CmtsIpMulticastMask": docsIetfBpi2CmtsIpMulticastMask,
       "docsIetfBpi2CmtsIpMulticastSAId": docsIetfBpi2CmtsIpMulticastSAId,
       "docsIetfBpi2CmtsIpMulticastSAType": docsIetfBpi2CmtsIpMulticastSAType,
       "docsIetfBpi2CmtsIpMulticastDataEncryptAlg": docsIetfBpi2CmtsIpMulticastDataEncryptAlg,
       "docsIetfBpi2CmtsIpMulticastDataAuthentAlg": docsIetfBpi2CmtsIpMulticastDataAuthentAlg,
       "docsIetfBpi2CmtsIpMulticastSAMapRequests": docsIetfBpi2CmtsIpMulticastSAMapRequests,
       "docsIetfBpi2CmtsIpMulticastSAMapReplies": docsIetfBpi2CmtsIpMulticastSAMapReplies,
       "docsIetfBpi2CmtsIpMulticastSAMapRejects": docsIetfBpi2CmtsIpMulticastSAMapRejects,
       "docsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode": docsIetfBpi2CmtsIpMulticastSAMapRejectErrorCode,
       "docsIetfBpi2CmtsIpMulticastSAMapRejectErrorString": docsIetfBpi2CmtsIpMulticastSAMapRejectErrorString,
       "docsIetfBpi2CmtsIpMulticastMapControl": docsIetfBpi2CmtsIpMulticastMapControl,
       "docsIetfBpi2CmtsIpMulticastMapStorageType": docsIetfBpi2CmtsIpMulticastMapStorageType,
       "docsIetfBpi2CmtsMulticastAuthTable": docsIetfBpi2CmtsMulticastAuthTable,
       "docsIetfBpi2CmtsMulticastAuthEntry": docsIetfBpi2CmtsMulticastAuthEntry,
       "docsIetfBpi2CmtsMulticastAuthSAId": docsIetfBpi2CmtsMulticastAuthSAId,
       "docsIetfBpi2CmtsMulticastAuthCmMacAddress": docsIetfBpi2CmtsMulticastAuthCmMacAddress,
       "docsIetfBpi2CmtsMulticastAuthControl": docsIetfBpi2CmtsMulticastAuthControl,
       "docsIetfBpi2CmtsCertObjects": docsIetfBpi2CmtsCertObjects,
       "docsIetfBpi2CmtsProvisionedCmCertTable": docsIetfBpi2CmtsProvisionedCmCertTable,
       "docsIetfBpi2CmtsProvisionedCmCertEntry": docsIetfBpi2CmtsProvisionedCmCertEntry,
       "docsIetfBpi2CmtsProvisionedCmCertMacAddress": docsIetfBpi2CmtsProvisionedCmCertMacAddress,
       "docsIetfBpi2CmtsProvisionedCmCertTrust": docsIetfBpi2CmtsProvisionedCmCertTrust,
       "docsIetfBpi2CmtsProvisionedCmCertSource": docsIetfBpi2CmtsProvisionedCmCertSource,
       "docsIetfBpi2CmtsProvisionedCmCertStatus": docsIetfBpi2CmtsProvisionedCmCertStatus,
       "docsIetfBpi2CmtsProvisionedCmCert": docsIetfBpi2CmtsProvisionedCmCert,
       "docsIetfBpi2CmtsCACertTable": docsIetfBpi2CmtsCACertTable,
       "docsIetfBpi2CmtsCACertEntry": docsIetfBpi2CmtsCACertEntry,
       "docsIetfBpi2CmtsCACertIndex": docsIetfBpi2CmtsCACertIndex,
       "docsIetfBpi2CmtsCACertSubject": docsIetfBpi2CmtsCACertSubject,
       "docsIetfBpi2CmtsCACertIssuer": docsIetfBpi2CmtsCACertIssuer,
       "docsIetfBpi2CmtsCACertSerialNumber": docsIetfBpi2CmtsCACertSerialNumber,
       "docsIetfBpi2CmtsCACertTrust": docsIetfBpi2CmtsCACertTrust,
       "docsIetfBpi2CmtsCACertSource": docsIetfBpi2CmtsCACertSource,
       "docsIetfBpi2CmtsCACertStatus": docsIetfBpi2CmtsCACertStatus,
       "docsIetfBpi2CmtsCACert": docsIetfBpi2CmtsCACert,
       "docsIetfBpi2CmtsCACertThumbprint": docsIetfBpi2CmtsCACertThumbprint,
       "docsIetfBpi2CodeDownloadControl": docsIetfBpi2CodeDownloadControl,
       "docsIetfBpi2CodeDownloadStatusCode": docsIetfBpi2CodeDownloadStatusCode,
       "docsIetfBpi2CodeDownloadStatusString": docsIetfBpi2CodeDownloadStatusString,
       "docsIetfBpi2CodeMfgOrgName": docsIetfBpi2CodeMfgOrgName,
       "docsIetfBpi2CodeMfgCodeAccessStart": docsIetfBpi2CodeMfgCodeAccessStart,
       "docsIetfBpi2CodeMfgCvcAccessStart": docsIetfBpi2CodeMfgCvcAccessStart,
       "docsIetfBpi2CodeCoSignerOrgName": docsIetfBpi2CodeCoSignerOrgName,
       "docsIetfBpi2CodeCoSignerCodeAccessStart": docsIetfBpi2CodeCoSignerCodeAccessStart,
       "docsIetfBpi2CodeCoSignerCvcAccessStart": docsIetfBpi2CodeCoSignerCvcAccessStart,
       "docsIetfBpi2CodeCvcUpdate": docsIetfBpi2CodeCvcUpdate,
       "docsIetfBpi2Conformance": docsIetfBpi2Conformance,
       "docsIetfBpi2Compliances": docsIetfBpi2Compliances,
       "docsIetfBpi2CmCompliance": docsIetfBpi2CmCompliance,
       "docsIetfBpi2CmtsCompliance": docsIetfBpi2CmtsCompliance,
       "docsIetfBpi2Groups": docsIetfBpi2Groups,
       "docsIetfBpi2CmGroup": docsIetfBpi2CmGroup,
       "docsIetfBpi2CmtsGroup": docsIetfBpi2CmtsGroup,
       "docsIetfBpi2CodeDownloadGroup": docsIetfBpi2CodeDownloadGroup}
)
