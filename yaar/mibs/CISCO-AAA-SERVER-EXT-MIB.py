# SNMP MIB module (CISCO-AAA-SERVER-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-AAA-SERVER-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:03 2026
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

(CiscoAAAProtocol,
 casConfigEntry) = mibBuilder.importSymbols(
    "CISCO-AAA-SERVER-MIB",
    "CiscoAAAProtocol",
    "casConfigEntry")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(TimeIntervalMin,
 TimeIntervalSec) = mibBuilder.importSymbols(
    "CISCO-TC",
    "TimeIntervalMin",
    "TimeIntervalSec")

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

ciscoAAAServerExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 367)
)
if mibBuilder.loadTexts:
    ciscoAAAServerExtMIB.setRevisions(
        ("2005-05-23 00:00",
         "2005-05-09 00:00",
         "2003-11-14 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAAAServerExtMIB.setLastUpdated("200505230000Z")
if mibBuilder.loadTexts:
    ciscoAAAServerExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAAAServerExtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-aaa@cisco.com")
if mibBuilder.loadTexts:
    ciscoAAAServerExtMIB.setDescription("This MIB is an extension to the CISCO-AAA-SERVER-MIB. This MIB module enhances the 'casConfigTable' to include other types of Server addresses. This also provides management of : - Generic configurations as applied on the AAA module. - Global configuration settings, i.e., settings for all the AAA Servers instrumented in one instance of this MIB. - Server Group configuration - Application-to-AAA Function-to-Server Group mapping configuration.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoAAAServerKeyEncrType(TextualConvention, Integer32):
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
        *(("plain", 1),
          ("encrypted", 2),
          ("notConfigured", 3))
    )

    if mibBuilder.loadTexts:
        description = "Encryption type used for the AAA Server auth key. plain(1) - Key is in Plain Text. encrypted(2) - Key is Encrypted. notConfigured(3) - Key is not configured. ."


# MIB Managed Objects in the order of their OIDs

_CiscoAAASvrExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAAASvrExtMIBObjects = _CiscoAAASvrExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1)
)
_CAAASvrExtGenericConfig_ObjectIdentity = ObjectIdentity
cAAASvrExtGenericConfig = _CAAASvrExtGenericConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 1)
)


class _CAAASvrExtLocalAccLogMaxSize_Type(Unsigned32):
    """Custom type cAAASvrExtLocalAccLogMaxSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_CAAASvrExtLocalAccLogMaxSize_Type.__name__ = "Unsigned32"
_CAAASvrExtLocalAccLogMaxSize_Object = MibScalar
cAAASvrExtLocalAccLogMaxSize = _CAAASvrExtLocalAccLogMaxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 1, 1),
    _CAAASvrExtLocalAccLogMaxSize_Type()
)
cAAASvrExtLocalAccLogMaxSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAASvrExtLocalAccLogMaxSize.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtLocalAccLogMaxSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cAAASvrExtLocalAccLogMaxSize.setDescription("The maximum size of the accounting log file in bytes. The log file is stored on local persistent storage at the device. If the size is set to a smaller value than the existing one, then smaller log will be available for view by the user.")


class _CAAASvrExtSvrGrpSvrListMaxEnt_Type(Unsigned32):
    """Custom type cAAASvrExtSvrGrpSvrListMaxEnt based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CAAASvrExtSvrGrpSvrListMaxEnt_Type.__name__ = "Unsigned32"
_CAAASvrExtSvrGrpSvrListMaxEnt_Object = MibScalar
cAAASvrExtSvrGrpSvrListMaxEnt = _CAAASvrExtSvrGrpSvrListMaxEnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 1, 2),
    _CAAASvrExtSvrGrpSvrListMaxEnt_Type()
)
cAAASvrExtSvrGrpSvrListMaxEnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAAASvrExtSvrGrpSvrListMaxEnt.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtSvrGrpSvrListMaxEnt.setDescription("The maximum number of AAA Server entries that the agent supports within a Server Group. This puts the restriction of number of AAA Servers in the 'cAAAServerList' of 'cAAASvrExtSvrGrpConfigTable'.")


class _CAAASvrExtAppToSvrGrpMaxEnt_Type(Unsigned32):
    """Custom type cAAASvrExtAppToSvrGrpMaxEnt based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 64),
    )


_CAAASvrExtAppToSvrGrpMaxEnt_Type.__name__ = "Unsigned32"
_CAAASvrExtAppToSvrGrpMaxEnt_Object = MibScalar
cAAASvrExtAppToSvrGrpMaxEnt = _CAAASvrExtAppToSvrGrpMaxEnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 1, 3),
    _CAAASvrExtAppToSvrGrpMaxEnt_Type()
)
cAAASvrExtAppToSvrGrpMaxEnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAAASvrExtAppToSvrGrpMaxEnt.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtAppToSvrGrpMaxEnt.setDescription("The maximum number of Server Groups entries that the agent supports for application type on per AAA operation basis excluding the 'Local' and 'Trivial' modes. This puts the restriction of number of Server Groups in the 'cAAASvrGrpList' of 'cAAASvrExtSerSvrGrpConfigTable'.")


class _CAAASvrExtClearAccLog_Type(Integer32):
    """Custom type cAAASvrExtClearAccLog based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("clear", 1),
          ("noOp", 2))
    )


_CAAASvrExtClearAccLog_Type.__name__ = "Integer32"
_CAAASvrExtClearAccLog_Object = MibScalar
cAAASvrExtClearAccLog = _CAAASvrExtClearAccLog_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 1, 4),
    _CAAASvrExtClearAccLog_Type()
)
cAAASvrExtClearAccLog.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAASvrExtClearAccLog.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtClearAccLog.setDescription("This object clears the accounting log, when set to 'clear'. No action is taken if this object is set to 'noOp'. When read, the value 'noOp' is returned.")


class _CAAALoginAuthTypeMSCHAP_Type(TruthValue):
    """Custom type cAAALoginAuthTypeMSCHAP based on TruthValue"""
    defaultValue = 2


_CAAALoginAuthTypeMSCHAP_Type.__name__ = "TruthValue"
_CAAALoginAuthTypeMSCHAP_Object = MibScalar
cAAALoginAuthTypeMSCHAP = _CAAALoginAuthTypeMSCHAP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 1, 5),
    _CAAALoginAuthTypeMSCHAP_Type()
)
cAAALoginAuthTypeMSCHAP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAALoginAuthTypeMSCHAP.setStatus("current")
if mibBuilder.loadTexts:
    cAAALoginAuthTypeMSCHAP.setDescription("This indicates whether the MSCHAP authentication mechanism should be used for authenticating the user through remote AAA Server during login. The value 'true(1)' indicates MSCHAP authentication should be used. The value 'false(2)' indicates that the default authentication mechanism should be used. The value of this object is used for authentication during user's login only.")
_CAAASvrExtSvrTableConfig_ObjectIdentity = ObjectIdentity
cAAASvrExtSvrTableConfig = _CAAASvrExtSvrTableConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2)
)
_CAAASvrExtConfigTable_Object = MibTable
cAAASvrExtConfigTable = _CAAASvrExtConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cAAASvrExtConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtConfigTable.setDescription("This table extends the 'casConfigTable' from CISCO-AAA-SERVER-MIB to provide configuration flexibility. An entry cannot be created until at least one of the following objects/object-set are instantiated : - cAAAServerAddrType and cAAAServerAddr set Or - casAddress of casConfigTable If both 'casAddress' and 'cAAAServerAddr'(along with 'cAAAServerAddrType') are set during the row creation, the values need to be consistent. Else it results in an error.")
_CAAASvrExtConfigEntry_Object = MibTableRow
cAAASvrExtConfigEntry = _CAAASvrExtConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cAAASvrExtConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtConfigEntry.setDescription("An entry (conceptual row) in cAAASvrExtConfigTable.")


class _CAAAServerAddrType_Type(InetAddressType):
    """Custom type cAAAServerAddrType based on InetAddressType"""
    defaultValue = 1


_CAAAServerAddrType_Type.__name__ = "InetAddressType"
_CAAAServerAddrType_Object = MibTableColumn
cAAAServerAddrType = _CAAAServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1, 1),
    _CAAAServerAddrType_Type()
)
cAAAServerAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerAddrType.setDescription("The type of address of the AAA Server as specified by object 'cAAAServerAddr'. If the user sets 'casAddress' column of the 'casConfigTable', then 'cAAAServerAddrType' is appropriately filled by the agent. If the user specifies a value other than 'ipv4', then the 'casAddress' is set to zero-length string.")
_CAAAServerAddr_Type = InetAddress
_CAAAServerAddr_Object = MibTableColumn
cAAAServerAddr = _CAAAServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1, 2),
    _CAAAServerAddr_Type()
)
cAAAServerAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerAddr.setDescription("The address of the AAA Server. If the users sets 'casAddress' column of the 'casConfigTable', then 'cAAAServerAddr' is appropriately filled by the agent.")


class _CAAAServerKeyEncrType_Type(CiscoAAAServerKeyEncrType):
    """Custom type cAAAServerKeyEncrType based on CiscoAAAServerKeyEncrType"""
    defaultValue = 1


_CAAAServerKeyEncrType_Type.__name__ = "CiscoAAAServerKeyEncrType"
_CAAAServerKeyEncrType_Object = MibTableColumn
cAAAServerKeyEncrType = _CAAAServerKeyEncrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1, 3),
    _CAAAServerKeyEncrType_Type()
)
cAAAServerKeyEncrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerKeyEncrType.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerKeyEncrType.setDescription("The encryption type of the corresponding instance of the server key 'casKey' in the augmented row of the 'casConfigTable'.")


class _CAAAServerDeadTime_Type(TimeIntervalMin):
    """Custom type cAAAServerDeadTime based on TimeIntervalMin"""
    defaultValue = 0

    subtypeSpec = TimeIntervalMin.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1440),
    )


_CAAAServerDeadTime_Type.__name__ = "TimeIntervalMin"
_CAAAServerDeadTime_Object = MibTableColumn
cAAAServerDeadTime = _CAAAServerDeadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1, 4),
    _CAAAServerDeadTime_Type()
)
cAAAServerDeadTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerDeadTime.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerDeadTime.setUnits("minutes")
if mibBuilder.loadTexts:
    cAAAServerDeadTime.setDescription("This indicates the length of time in minutes that the system will mark the server dead when a AAA server does not respond to an authentication request. During the interval of the dead time, any authentication request that comes up would not be sent to that AAA server that was marked as dead. This value overrides value set in the 'cAAAServerProtoDeadTime' of the 'cAAASvrExtProtocolParamTable' for this server. If this value is zero, then the value set in the 'cAAAServerProtoDeadTime' is used.")


class _CAAAServerTimeOut_Type(TimeIntervalSec):
    """Custom type cAAAServerTimeOut based on TimeIntervalSec"""
    defaultValue = 0

    subtypeSpec = TimeIntervalSec.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_CAAAServerTimeOut_Type.__name__ = "TimeIntervalSec"
_CAAAServerTimeOut_Object = MibTableColumn
cAAAServerTimeOut = _CAAAServerTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1, 5),
    _CAAAServerTimeOut_Type()
)
cAAAServerTimeOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerTimeOut.setUnits("seconds")
if mibBuilder.loadTexts:
    cAAAServerTimeOut.setDescription("The time in seconds between retransmissions to the AAA server.This value overrides value set in the 'cAAAServerProtoTimeOut' of the 'cAAASvrExtProtocolParamTable' for this server. If this value is zero, then the value set in the 'cAAAServerProtoTimeOut' is used.")


class _CAAAServerRetransmits_Type(Unsigned32):
    """Custom type cAAAServerRetransmits based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CAAAServerRetransmits_Type.__name__ = "Unsigned32"
_CAAAServerRetransmits_Object = MibTableColumn
cAAAServerRetransmits = _CAAAServerRetransmits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1, 6),
    _CAAAServerRetransmits_Type()
)
cAAAServerRetransmits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerRetransmits.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerRetransmits.setUnits("retransmits")
if mibBuilder.loadTexts:
    cAAAServerRetransmits.setDescription("The additional number of times the AAA server should be tried by the AAA client before giving up on the server. This value overrides value set in the 'cAAAServerProtoTimeOut' of the 'cAAASvrExtProtocolParamTable' for this server. If this value is zero, then the value set in the 'cAAAServerProtoRetransmits' is used.")


class _CAAAServerRootDN_Type(SnmpAdminString):
    """Custom type cAAAServerRootDN based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CAAAServerRootDN_Type.__name__ = "SnmpAdminString"
_CAAAServerRootDN_Object = MibTableColumn
cAAAServerRootDN = _CAAAServerRootDN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1, 7),
    _CAAAServerRootDN_Type()
)
cAAAServerRootDN.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerRootDN.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerRootDN.setDescription("This object specifies the root Distinguished Name to be used in authenticating the access to LDAP server database.")


class _CAAAServerIdleTime_Type(TimeIntervalMin):
    """Custom type cAAAServerIdleTime based on TimeIntervalMin"""
    defaultValue = 0

    subtypeSpec = TimeIntervalMin.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1440),
    )


_CAAAServerIdleTime_Type.__name__ = "TimeIntervalMin"
_CAAAServerIdleTime_Object = MibTableColumn
cAAAServerIdleTime = _CAAAServerIdleTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1, 8),
    _CAAAServerIdleTime_Type()
)
cAAAServerIdleTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerIdleTime.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerIdleTime.setUnits("minutes")
if mibBuilder.loadTexts:
    cAAAServerIdleTime.setDescription("This indicates the time interval in minutes, at which the system will periodically test the AAA Server by sending test packets to the server. The default value of 0 means that the AAA server will not be tested periodically.")


class _CAAAServerTestUser_Type(SnmpAdminString):
    """Custom type cAAAServerTestUser based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CAAAServerTestUser_Type.__name__ = "SnmpAdminString"
_CAAAServerTestUser_Object = MibTableColumn
cAAAServerTestUser = _CAAAServerTestUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1, 9),
    _CAAAServerTestUser_Type()
)
cAAAServerTestUser.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerTestUser.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerTestUser.setDescription("The username to be used in the test packets sent to AAA Server to test if the Server responds to the requests or not.")


class _CAAAServerTestPassword_Type(SnmpAdminString):
    """Custom type cAAAServerTestPassword based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CAAAServerTestPassword_Type.__name__ = "SnmpAdminString"
_CAAAServerTestPassword_Object = MibTableColumn
cAAAServerTestPassword = _CAAAServerTestPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 2, 1, 1, 10),
    _CAAAServerTestPassword_Type()
)
cAAAServerTestPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerTestPassword.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerTestPassword.setDescription("The password to be used in test packets sent to AAA Server to test if the Server responds to the requests or not. A zero-length string is always returned when this object is read.")
_CAAASvrExtProtoParamConfig_ObjectIdentity = ObjectIdentity
cAAASvrExtProtoParamConfig = _CAAASvrExtProtoParamConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3)
)
_CAAASvrExtProtocolParamTable_Object = MibTable
cAAASvrExtProtocolParamTable = _CAAASvrExtProtocolParamTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cAAASvrExtProtocolParamTable.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtProtocolParamTable.setDescription("This table contains the per-protocol parameters for use by all AAA Servers instrumented in one instance of this MIB.")
_CAAASvrExtProtocolParamEntry_Object = MibTableRow
cAAASvrExtProtocolParamEntry = _CAAASvrExtProtocolParamEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3, 1, 1)
)
cAAASvrExtProtocolParamEntry.setIndexNames(
    (0, "CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtocol"),
)
if mibBuilder.loadTexts:
    cAAASvrExtProtocolParamEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtProtocolParamEntry.setDescription("An entry (conceptual row) in 'cAAASvrExtProtocolParamTable'. Each row of the table indicates the protocol parameters setting for a particular AAA protocol. New entries can not be created. The existing rows can only be modified.")
_CAAAServerProtocol_Type = CiscoAAAProtocol
_CAAAServerProtocol_Object = MibTableColumn
cAAAServerProtocol = _CAAAServerProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3, 1, 1, 1),
    _CAAAServerProtocol_Type()
)
cAAAServerProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cAAAServerProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerProtocol.setDescription("The AAA Protocol for which these settings are being applied.")


class _CAAAServerProtoAuthKey_Type(DisplayString):
    """Custom type cAAAServerProtoAuthKey based on DisplayString"""
    defaultValue = OctetString("")


_CAAAServerProtoAuthKey_Type.__name__ = "DisplayString"
_CAAAServerProtoAuthKey_Object = MibTableColumn
cAAAServerProtoAuthKey = _CAAAServerProtoAuthKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3, 1, 1, 2),
    _CAAAServerProtoAuthKey_Type()
)
cAAAServerProtoAuthKey.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAAServerProtoAuthKey.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerProtoAuthKey.setDescription("The key used in encrypting the packets passed between the AAA server and the client.This key must match the one configured on the server. This Object is similar to the 'caskey'. If the 'caskey' of the 'casConfigTable' is administratively set to zero length string, then this key used. Retrieving the value of this object via SNMP will always return an empty string for security reasons.")


class _CAAAServerProtoKeyEncrType_Type(CiscoAAAServerKeyEncrType):
    """Custom type cAAAServerProtoKeyEncrType based on CiscoAAAServerKeyEncrType"""
    defaultValue = 1


_CAAAServerProtoKeyEncrType_Type.__name__ = "CiscoAAAServerKeyEncrType"
_CAAAServerProtoKeyEncrType_Object = MibTableColumn
cAAAServerProtoKeyEncrType = _CAAAServerProtoKeyEncrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3, 1, 1, 3),
    _CAAAServerProtoKeyEncrType_Type()
)
cAAAServerProtoKeyEncrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAAServerProtoKeyEncrType.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerProtoKeyEncrType.setDescription("The encryption type of the server key 'cAAAServerProtoAuthKey'.")


class _CAAAServerProtoDeadTime_Type(TimeIntervalMin):
    """Custom type cAAAServerProtoDeadTime based on TimeIntervalMin"""
    defaultValue = 0

    subtypeSpec = TimeIntervalMin.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1440),
    )


_CAAAServerProtoDeadTime_Type.__name__ = "TimeIntervalMin"
_CAAAServerProtoDeadTime_Object = MibTableColumn
cAAAServerProtoDeadTime = _CAAAServerProtoDeadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3, 1, 1, 4),
    _CAAAServerProtoDeadTime_Type()
)
cAAAServerProtoDeadTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAAServerProtoDeadTime.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerProtoDeadTime.setUnits("minutes")
if mibBuilder.loadTexts:
    cAAAServerProtoDeadTime.setDescription("The DeadTime setting for AAA Servers. If 'cAAAServerDeadTime' of 'cAAASvrExtConfigTable' is zero, this value is used. This indicates the length of time in minutes that the system will mark the server dead when a AAA server does not respond to an authentication request. During the interval of the dead time, any authentication request that comes up would not be sent to that AAA server that was marked as dead. The default value of 0 means that the AAA servers will not be marked dead if they do not respond.")


class _CAAAServerProtoTimeOut_Type(TimeIntervalSec):
    """Custom type cAAAServerProtoTimeOut based on TimeIntervalSec"""
    defaultValue = 1

    subtypeSpec = TimeIntervalSec.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CAAAServerProtoTimeOut_Type.__name__ = "TimeIntervalSec"
_CAAAServerProtoTimeOut_Object = MibTableColumn
cAAAServerProtoTimeOut = _CAAAServerProtoTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3, 1, 1, 5),
    _CAAAServerProtoTimeOut_Type()
)
cAAAServerProtoTimeOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAAServerProtoTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerProtoTimeOut.setUnits("seconds")
if mibBuilder.loadTexts:
    cAAAServerProtoTimeOut.setDescription("The time in seconds between retransmissions to the AAA server. If 'cAAAServerTimeOut' of 'cAAASvrExtConfigTable' is zero , this value is used.")


class _CAAAServerProtoRetransmits_Type(Unsigned32):
    """Custom type cAAAServerProtoRetransmits based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CAAAServerProtoRetransmits_Type.__name__ = "Unsigned32"
_CAAAServerProtoRetransmits_Object = MibTableColumn
cAAAServerProtoRetransmits = _CAAAServerProtoRetransmits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3, 1, 1, 6),
    _CAAAServerProtoRetransmits_Type()
)
cAAAServerProtoRetransmits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAAServerProtoRetransmits.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerProtoRetransmits.setUnits("retransmits")
if mibBuilder.loadTexts:
    cAAAServerProtoRetransmits.setDescription("The additional number of times the AAA server should be tried by the AAA client before giving up on the server. If 'cAAAServerRetransmits' of 'cAAASvrExtConfigTable' is zero, this value is used.")


class _CAAAServerProtoSvrTableMaxEnt_Type(Unsigned32):
    """Custom type cAAAServerProtoSvrTableMaxEnt based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CAAAServerProtoSvrTableMaxEnt_Type.__name__ = "Unsigned32"
_CAAAServerProtoSvrTableMaxEnt_Object = MibTableColumn
cAAAServerProtoSvrTableMaxEnt = _CAAAServerProtoSvrTableMaxEnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3, 1, 1, 7),
    _CAAAServerProtoSvrTableMaxEnt_Type()
)
cAAAServerProtoSvrTableMaxEnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAAAServerProtoSvrTableMaxEnt.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerProtoSvrTableMaxEnt.setDescription("Each instance of this object specifies the maximum number of AAA server entries in the 'casConfigTable', for a particular protocol.")


class _CAAAServerProtoDirectedReq_Type(TruthValue):
    """Custom type cAAAServerProtoDirectedReq based on TruthValue"""
    defaultValue = 2


_CAAAServerProtoDirectedReq_Type.__name__ = "TruthValue"
_CAAAServerProtoDirectedReq_Object = MibTableColumn
cAAAServerProtoDirectedReq = _CAAAServerProtoDirectedReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 3, 1, 1, 8),
    _CAAAServerProtoDirectedReq_Type()
)
cAAAServerProtoDirectedReq.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAAServerProtoDirectedReq.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerProtoDirectedReq.setDescription("This object is to specify whether a user could choose a AAA server for authentication during login. The value 'true(1)' indicates that a user can specify the remote AAA server for authentication during login. If the user specifies the login name as 'username@hostname', then the authentication request will be sent to remote AAA server 'hostname' with username as 'username'. An entry should exist in cAAASvrExtConfigTable with 'cAAAServerAddr' value 'hostname'. The configuration in cAAASvrExtAppSvrGrpConfigTable is not used, if the specified remote AAA server fails to respond. The value 'false(2)' indicates user cannot specify the remote AAA server for authentication during login. If user specifies the login name as 'username@hostname', then the complete string will be treated as username and the user will be authenticated as per configuration in cAAASvrExtAppSvrGrpConfigTable.")
_CAAASvrExtSvrGrpConfig_ObjectIdentity = ObjectIdentity
cAAASvrExtSvrGrpConfig = _CAAASvrExtSvrGrpConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4)
)
_CAAASvrExtSvrGrpConfigTable_Object = MibTable
cAAASvrExtSvrGrpConfigTable = _CAAASvrExtSvrGrpConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cAAASvrExtSvrGrpConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtSvrGrpConfigTable.setDescription("A table consisting of entries for Server Groups. A server group consists of a number of AAA servers implementing the same AAA protocol. Multiple server groups (usually one group for TACACS+ and one group for RADIUS) can be used for the same service for authentication, authorization and accounting purpose. An entry cannot be created until following objects are instantiated - cAAASvrGrpName - cAAASvrGrpProtocol - cAAAServerList with at least one member Note that an implementation may support any number of permanent rows which cannot be deleted. These permanent groups are system defined groups and not created by the user.")
_CAAASvrExtSvrGrpConfigEntry_Object = MibTableRow
cAAASvrExtSvrGrpConfigEntry = _CAAASvrExtSvrGrpConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 1, 1)
)
cAAASvrExtSvrGrpConfigEntry.setIndexNames(
    (0, "CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpIndex"),
)
if mibBuilder.loadTexts:
    cAAASvrExtSvrGrpConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtSvrGrpConfigEntry.setDescription("An entry (conceptual row) in the cAAASvrExtSvrGrpConfigTable. ")


class _CAAASvrGrpIndex_Type(Unsigned32):
    """Custom type cAAASvrGrpIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CAAASvrGrpIndex_Type.__name__ = "Unsigned32"
_CAAASvrGrpIndex_Object = MibTableColumn
cAAASvrGrpIndex = _CAAASvrGrpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 1, 1, 1),
    _CAAASvrGrpIndex_Type()
)
cAAASvrGrpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cAAASvrGrpIndex.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpIndex.setDescription("The index for each of the Server Group entries.")


class _CAAASvrGrpName_Type(SnmpAdminString):
    """Custom type cAAASvrGrpName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CAAASvrGrpName_Type.__name__ = "SnmpAdminString"
_CAAASvrGrpName_Object = MibTableColumn
cAAASvrGrpName = _CAAASvrGrpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 1, 1, 2),
    _CAAASvrGrpName_Type()
)
cAAASvrGrpName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAASvrGrpName.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpName.setDescription("The name of the Server Group. The 'cAAASvrGrpName' has to be specified by the user during the creation of this row entry. The cAAASvrGrpName can not be modified when cAAASvrGrpConfigRowStatus is 'active'.")


class _CAAASvrGrpProtocol_Type(CiscoAAAProtocol):
    """Custom type cAAASvrGrpProtocol based on CiscoAAAProtocol"""
    defaultValue = 1


_CAAASvrGrpProtocol_Type.__name__ = "CiscoAAAProtocol"
_CAAASvrGrpProtocol_Object = MibTableColumn
cAAASvrGrpProtocol = _CAAASvrGrpProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 1, 1, 3),
    _CAAASvrGrpProtocol_Type()
)
cAAASvrGrpProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAASvrGrpProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpProtocol.setDescription("The AAA Protocol to which this Server Group belongs to. The cAAASvrGrpProtocol can not be modified when cAAASvrGrpConfigRowStatus is 'active'.")


class _CAAAServerList_Type(OctetString):
    """Custom type cAAAServerList based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 256),
    )


_CAAAServerList_Type.__name__ = "OctetString"
_CAAAServerList_Object = MibTableColumn
cAAAServerList = _CAAAServerList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 1, 1, 4),
    _CAAAServerList_Type()
)
cAAAServerList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAAServerList.setStatus("current")
if mibBuilder.loadTexts:
    cAAAServerList.setDescription("This represents ordered list of AAA Servers which form this Server Group. This object contains list of the AAA Servers as defined in the 'casConfigTable'. The value of this object is a concatenation of one or more 4-octet strings, where each 4-octet string represents a 32-bit 'casIndex' value of 'casConfigTable' in network byte order. This Index along with the 'cAAASvrGrpProtocol' that is set in the same row form the composite index in the 'casConfigTable'. The order in which servers occur within the value of this object determines the Server priority in that group. The first one will be 'Primary' and the rest are 'secondary' ( others). At least one index has to be provided when creating this row. A Server Group can not exist without any members. The maximum AAA Servers that can be specified is limited by 'cAAASvrExtSvrGrpSvrListMaxEnt' value.")
_CAAASvrGrpConfigRowStatus_Type = RowStatus
_CAAASvrGrpConfigRowStatus_Object = MibTableColumn
cAAASvrGrpConfigRowStatus = _CAAASvrGrpConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 1, 1, 5),
    _CAAASvrGrpConfigRowStatus_Type()
)
cAAASvrGrpConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAASvrGrpConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpConfigRowStatus.setDescription("The status of this conceptual row.This object can not be set to 'active' unless the corresponding value of 'cAAASvrGrpName' is unique. Once value of this object is set to 'active', the associated entry can not be modified except destroyed by setting this object to destroy(6).")


class _CAAASvrGrpConfigDeadTime_Type(TimeIntervalMin):
    """Custom type cAAASvrGrpConfigDeadTime based on TimeIntervalMin"""
    defaultValue = 0

    subtypeSpec = TimeIntervalMin.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1440),
    )


_CAAASvrGrpConfigDeadTime_Type.__name__ = "TimeIntervalMin"
_CAAASvrGrpConfigDeadTime_Object = MibTableColumn
cAAASvrGrpConfigDeadTime = _CAAASvrGrpConfigDeadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 1, 1, 6),
    _CAAASvrGrpConfigDeadTime_Type()
)
cAAASvrGrpConfigDeadTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAASvrGrpConfigDeadTime.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpConfigDeadTime.setUnits("minutes")
if mibBuilder.loadTexts:
    cAAASvrGrpConfigDeadTime.setDescription("The DeadTime setting for AAA Server Group. This indicates the length of time in minutes that the system will mark the server dead when a AAA server does not respond to an authentication request. During the interval of the dead time, any authentication request that comes up would not be sent to that AAA server that was marked as dead. The default value of 0 means that the AAA servers will not be marked dead if they do not respond.")
_CAAASvrExtSvrGrpLDAPConfigTable_Object = MibTable
cAAASvrExtSvrGrpLDAPConfigTable = _CAAASvrExtSvrGrpLDAPConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cAAASvrExtSvrGrpLDAPConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtSvrGrpLDAPConfigTable.setDescription("This table is extension to cAAASvrExtSvrGrpConfigTable. An entry will be created in this table by the agent whenever an entry is created in cAAASvrExtSvrGrpConfigTable with cAAASvrGrpProtocol set to 'ldap'. An entry will get destroyed by the agent whenever corresponding entry in cAAASvrExtSvrGrpConfigTable identified by cAAASvrGrpIndex is destroyed. The SNMP Manager can not create or destroy entries in this table. The SNMP Manager can modify columnar objects in this table.")
_CAAASvrExtSvrGrpLDAPConfigEntry_Object = MibTableRow
cAAASvrExtSvrGrpLDAPConfigEntry = _CAAASvrExtSvrGrpLDAPConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 2, 1)
)
cAAASvrExtSvrGrpLDAPConfigEntry.setIndexNames(
    (0, "CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpIndex"),
)
if mibBuilder.loadTexts:
    cAAASvrExtSvrGrpLDAPConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtSvrGrpLDAPConfigEntry.setDescription("An entry in the table. Each entry corresponds to LDAP server group identified by a corresponding entry in cAAASvrExtSvrGrpConfigTable with cAAASvrGrpProtocol value of 'ldap'. Each entry contains information on LDAP Base Distinguished Name, Filter and user profile.")


class _CAAASvrGrpLDAPBaseDN_Type(SnmpAdminString):
    """Custom type cAAASvrGrpLDAPBaseDN based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CAAASvrGrpLDAPBaseDN_Type.__name__ = "SnmpAdminString"
_CAAASvrGrpLDAPBaseDN_Object = MibTableColumn
cAAASvrGrpLDAPBaseDN = _CAAASvrGrpLDAPBaseDN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 2, 1, 1),
    _CAAASvrGrpLDAPBaseDN_Type()
)
cAAASvrGrpLDAPBaseDN.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAASvrGrpLDAPBaseDN.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpLDAPBaseDN.setDescription("This object specifies the base entry in the LDAP hierarchy where the LDAP server should begin searching when it receives an authorization request.")


class _CAAASvrGrpLDAPFilterUser_Type(SnmpAdminString):
    """Custom type cAAASvrGrpLDAPFilterUser based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CAAASvrGrpLDAPFilterUser_Type.__name__ = "SnmpAdminString"
_CAAASvrGrpLDAPFilterUser_Object = MibTableColumn
cAAASvrGrpLDAPFilterUser = _CAAASvrGrpLDAPFilterUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 2, 1, 2),
    _CAAASvrGrpLDAPFilterUser_Type()
)
cAAASvrGrpLDAPFilterUser.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAASvrGrpLDAPFilterUser.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpLDAPFilterUser.setReference("RFC2254 - Section 3. LDAP Search Filter Definition.")
if mibBuilder.loadTexts:
    cAAASvrGrpLDAPFilterUser.setDescription("This object specifies the filter to be used to search user entry in LDAP server database.")


class _CAAASvrGrpLDAPUserProfile_Type(SnmpAdminString):
    """Custom type cAAASvrGrpLDAPUserProfile based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CAAASvrGrpLDAPUserProfile_Type.__name__ = "SnmpAdminString"
_CAAASvrGrpLDAPUserProfile_Object = MibTableColumn
cAAASvrGrpLDAPUserProfile = _CAAASvrGrpLDAPUserProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 4, 2, 1, 3),
    _CAAASvrGrpLDAPUserProfile_Type()
)
cAAASvrGrpLDAPUserProfile.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAAASvrGrpLDAPUserProfile.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpLDAPUserProfile.setDescription("This object specifies the attribute type for user profile private attribute. This attribute is requested in search request to the LDAP server.")
_CAAASvrExtAppSvrGrpMapConfig_ObjectIdentity = ObjectIdentity
cAAASvrExtAppSvrGrpMapConfig = _CAAASvrExtAppSvrGrpMapConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 5)
)
_CAAASvrExtAppSvrGrpConfigTable_Object = MibTable
cAAASvrExtAppSvrGrpConfigTable = _CAAASvrExtAppSvrGrpConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cAAASvrExtAppSvrGrpConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtAppSvrGrpConfigTable.setDescription("A table associating the AAA server groups for specific AAA function for a given Application and Application Sub-Type. If the device encounters ERRORs from server(s) in first group of 'cAAASvrGrpList',it will try servers in next server group. The order in which Server Groups occur within the value of 'cAAASvrGrpList' decides the order of trial for AAA function. Similarly, within a server group, each server in the group will be tried one by one until one of them responds with either SUCCESS or FAIL. In case all the Server Groups return ERROR, 'Local' mechanism ('cAAASvrGrpLocal') followed by 'Trivial' mechanism ('cAAASvrGrpTrivial') are tried, if so configured.")
_CAAASvrExtAppSvrGrpConfigEntry_Object = MibTableRow
cAAASvrExtAppSvrGrpConfigEntry = _CAAASvrExtAppSvrGrpConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 5, 1, 1)
)
cAAASvrExtAppSvrGrpConfigEntry.setIndexNames(
    (0, "CISCO-AAA-SERVER-EXT-MIB", "cAAAApplicationType"),
    (0, "CISCO-AAA-SERVER-EXT-MIB", "cAAAApplicationSubType"),
    (0, "CISCO-AAA-SERVER-EXT-MIB", "cAAAFunction"),
)
if mibBuilder.loadTexts:
    cAAASvrExtAppSvrGrpConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtAppSvrGrpConfigEntry.setDescription("An entry (conceptual row) in the cAAASvrExtSerSvrGrpConfigTable. New entries can not be created. The existing rows only can be modified.")


class _CAAAApplicationType_Type(Integer32):
    """Custom type cAAAApplicationType based on Integer32"""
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
          ("login", 2),
          ("dhchap", 3),
          ("iSCSI", 4))
    )


_CAAAApplicationType_Type.__name__ = "Integer32"
_CAAAApplicationType_Object = MibTableColumn
cAAAApplicationType = _CAAAApplicationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 5, 1, 1, 1),
    _CAAAApplicationType_Type()
)
cAAAApplicationType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cAAAApplicationType.setStatus("current")
if mibBuilder.loadTexts:
    cAAAApplicationType.setReference(" - Fibre Channel Security Protocols (FC-SP) REV. 1.0, T11 FC-SP Working Document T11/03-149v0.pdf - Challenge Handshake Authentication Protocol (CHAP) RFC 1994 - iSCSI Internet Draft .")
if mibBuilder.loadTexts:
    cAAAApplicationType.setDescription("The Application type for which this AAA configuration is applied. Each of these applications uses AAA services on the device. 'login' application includes console, telnet and SSH based login using the username and password. DHCHAP (Diffie Hellman Challenge Handshake Authentication Protocol) is a FC-SP compliant authentication protocol that can be used for switch-to-switch, host-to-switch and host-to-host authentication. DHCHAP is of the applications for AAA. DH-CHAP is basically combination of bi-directional CHAP authentication ([4]) with Diffie-Hellman exchange. iSCSI (Small Computer Systems Interface over IP) is an SCSI transport protocol for mapping of block-oriented storage data over TCP/IP networks. The 'default' application type indicates the default configurations which can be used by all the applications, unless overridden by specific application types.")


class _CAAAApplicationSubType_Type(Integer32):
    """Custom type cAAAApplicationSubType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("all", 1),
          ("console", 2))
    )


_CAAAApplicationSubType_Type.__name__ = "Integer32"
_CAAAApplicationSubType_Object = MibTableColumn
cAAAApplicationSubType = _CAAAApplicationSubType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 5, 1, 1, 2),
    _CAAAApplicationSubType_Type()
)
cAAAApplicationSubType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cAAAApplicationSubType.setStatus("current")
if mibBuilder.loadTexts:
    cAAAApplicationSubType.setDescription("The Application Sub-Type. This is very specific to the application attached and indicates the sub-application. For 'login' application: - If the 'cAAAApplicationSubType' is 'all', the configuration appearing in the corresponding row is used by all the 'login' applications. - If the 'cAAAApplicationSubType' is 'console', console login uses this configuration instead of the 'all'. For the 'dhchap' application, the only allowed 'cAAAApplicationSubType' is 'all'. This means, the configuration appearing in the corresponding row is used by all the 'dhchap' applications. For the 'iSCSI' application, the only allowed 'cAAAApplicationSubType' is 'all'. This means, the configuration appearing in the corresponding row is used by all the iSCSI applications. For the 'default' application, - the allowed 'cAAAApplicationSubType' values are 'all' and 'console', when 'cAAAFunction' is 'authorization' - the allowed 'cAAAApplicationSubType' value is 'all', when 'cAAAFunction' is 'accounting' .")


class _CAAAFunction_Type(Integer32):
    """Custom type cAAAFunction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("authentication", 1),
          ("authorization", 2),
          ("accounting", 3))
    )


_CAAAFunction_Type.__name__ = "Integer32"
_CAAAFunction_Object = MibTableColumn
cAAAFunction = _CAAAFunction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 5, 1, 1, 3),
    _CAAAFunction_Type()
)
cAAAFunction.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cAAAFunction.setStatus("current")
if mibBuilder.loadTexts:
    cAAAFunction.setDescription("The AAA function to which this application configuration row corresponds to.")
_CAAASvrGrpLocal_Type = TruthValue
_CAAASvrGrpLocal_Object = MibTableColumn
cAAASvrGrpLocal = _CAAASvrGrpLocal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 5, 1, 1, 4),
    _CAAASvrGrpLocal_Type()
)
cAAASvrGrpLocal.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAASvrGrpLocal.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpLocal.setDescription("The value 'true(1)' indicates 'Local' AAA is allowed. The value 'false(2)' indicates 'Local' AAA is not allowed. 'Local' AAA is used only after trying all the Server Groups in the 'cAAASvrGrpList'. The 'Local' AAA means all the AAA functions are performed using the local AAA Service provided in the Device. The value of this object can not be set to 'false' in the following conditions : - 'cAAAApplicationType' is 'default' and 'cAAAFuction' is 'authentication' or 'accounting' and - value of corresponding instance of 'cAAASvrGrpTrivial' is 'false' and no server groups configured in the value of the corresponding instance of 'cAAASvrGrpList' The value of this object can not be set to 'true' if the 'cAAAFuction' value is 'authorization'.")
_CAAASvrGrpTrivial_Type = TruthValue
_CAAASvrGrpTrivial_Object = MibTableColumn
cAAASvrGrpTrivial = _CAAASvrGrpTrivial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 5, 1, 1, 5),
    _CAAASvrGrpTrivial_Type()
)
cAAASvrGrpTrivial.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAASvrGrpTrivial.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpTrivial.setDescription("The value 'true(1)' indicates 'Trivial' AAA is allowed. The value 'false(2)' indicates 'Trivial' AAA is not allowed. 'Trivial' AAA is used only after trying all the Server Groups in the 'cAAASvrGrpList' and 'Local' AAA (if configured). Trivial AAA corresponds to one of the following based on the value of corresponding instance of 'AAAFunction': - User name based authentication, if 'cAAAFunction' value is 'authentication' - No Authorization check, if 'cAAAFunction' value is 'authorization' - No accounting, if 'cAAAFunction' value is 'accounting' The value of this object can not be set to 'false' in the following conditions : - 'cAAAApplicationSubType' is 'all' and 'cAAAFuction' is 'authorization' and - value of corresponding instance of 'cAAASvrGrpLocal' is 'false' and no server groups configured in the value of the corresponding instance of 'cAAASvrGrpList' The value of this object can not be set to 'true' in the following conditions : - when 'cAAAApplicationType' is 'iSCSI' , 'cAAAApplicationSubType' is 'all' and 'cAAAFuction' is 'authentication' - when 'cAAAApplicationType' is 'dhchap' , 'cAAAApplicationSubType' is 'all' and 'cAAAFuction' is 'authentication' .")


class _CAAASvrGrpList_Type(OctetString):
    """Custom type cAAASvrGrpList based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CAAASvrGrpList_Type.__name__ = "OctetString"
_CAAASvrGrpList_Object = MibTableColumn
cAAASvrGrpList = _CAAASvrGrpList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 1, 5, 1, 1, 6),
    _CAAASvrGrpList_Type()
)
cAAASvrGrpList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAAASvrGrpList.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrGrpList.setDescription("This represents ordered list of AAA Server Groups that are configured for this application to perform AAA functions. This object contains list of the AAA Server Groups as defined in the 'cAAASvrExtSvrGrpConfigTable'. The value of this object is a concatenation of zero or more 4-octet strings, where each 4-octet string represents a 32-bit 'cAAASvrGrpIndex' value of server group ('cAAASvrExtSvrGrpConfigTable') in network byte order. The order in which Server Groups occur within the value of this object determines the Server Group priority in the list. The maximum number of Server Groups that can be specified in this row is limited by 'cAAASvrExtAppToSvrGrpMaxEnt' value.")
_CiscoAAASvrExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAAASvrExtMIBConformance = _CiscoAAASvrExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2)
)
_CiscoAAASvrExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAAASvrExtMIBCompliances = _CiscoAAASvrExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 1)
)
_CiscoAAASvrExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAAASvrExtMIBGroups = _CiscoAAASvrExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2)
)
casConfigEntry.registerAugmentions(
    ("CISCO-AAA-SERVER-EXT-MIB",
     "cAAASvrExtConfigEntry")
)
cAAASvrExtConfigEntry.setIndexNames(*casConfigEntry.getIndexNames())

# Managed Objects groups

cAAASvrExtGenericConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 1)
)
cAAASvrExtGenericConfGroup.setObjects(
    ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtLocalAccLogMaxSize")
)
if mibBuilder.loadTexts:
    cAAASvrExtGenericConfGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cAAASvrExtGenericConfGroup.setDescription("A collection of objects Generic configuration.")

cAAASvrExtSvrTableConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 2)
)
cAAASvrExtSvrTableConfGroup.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerAddrType"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerAddr"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerKeyEncrType"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerDeadTime"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerTimeOut"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerRetransmits"))
)
if mibBuilder.loadTexts:
    cAAASvrExtSvrTableConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtSvrTableConfGroup.setDescription("A collection of objects for AAA Server configuration.")

cAAASvrExtProtoParamConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 3)
)
cAAASvrExtProtoParamConfigGroup.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoAuthKey"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoKeyEncrType"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoDeadTime"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoTimeOut"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoRetransmits"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoSvrTableMaxEnt"))
)
if mibBuilder.loadTexts:
    cAAASvrExtProtoParamConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cAAASvrExtProtoParamConfigGroup.setDescription("A collection of objects for AAA per-protocol parameter configuration.")

cAAASvrExtSvrGroupConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 4)
)
cAAASvrExtSvrGroupConfGroup.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpName"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpProtocol"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerList"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpConfigRowStatus"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrGrpSvrListMaxEnt"))
)
if mibBuilder.loadTexts:
    cAAASvrExtSvrGroupConfGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cAAASvrExtSvrGroupConfGroup.setDescription("A collection of objects for AAA Server Group configuration.")

cAAASvrExtAppSvrGroupConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 5)
)
cAAASvrExtAppSvrGroupConfGroup.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpLocal"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpTrivial"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpList"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtAppToSvrGrpMaxEnt"))
)
if mibBuilder.loadTexts:
    cAAASvrExtAppSvrGroupConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtAppSvrGroupConfGroup.setDescription("A collection of objects for Application-to-Server Group mapping configuration.")

cAAASvrExtGenericConfGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 6)
)
cAAASvrExtGenericConfGroup1.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtLocalAccLogMaxSize"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtClearAccLog"))
)
if mibBuilder.loadTexts:
    cAAASvrExtGenericConfGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtGenericConfGroup1.setDescription("A collection of objects Generic configuration.")

cAAASvrExtGenericConfGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 7)
)
cAAASvrExtGenericConfGroup2.setObjects(
    ("CISCO-AAA-SERVER-EXT-MIB", "cAAALoginAuthTypeMSCHAP")
)
if mibBuilder.loadTexts:
    cAAASvrExtGenericConfGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtGenericConfGroup2.setDescription("A collection of objects Generic configuration.")

cAAASvrExtSvrGroupConfGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 8)
)
cAAASvrExtSvrGroupConfGroup2.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpName"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpProtocol"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerList"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpConfigRowStatus"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrGrpSvrListMaxEnt"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpConfigDeadTime"))
)
if mibBuilder.loadTexts:
    cAAASvrExtSvrGroupConfGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtSvrGroupConfGroup2.setDescription("A collection of objects for AAA Server Group configuration.")

cAAASvrExtProtoParamConfigGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 9)
)
cAAASvrExtProtoParamConfigGroup1.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoAuthKey"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoKeyEncrType"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoDeadTime"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoTimeOut"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoRetransmits"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoSvrTableMaxEnt"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerProtoDirectedReq"))
)
if mibBuilder.loadTexts:
    cAAASvrExtProtoParamConfigGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtProtoParamConfigGroup1.setDescription("A collection of objects for AAA per-protocol parameter configuration.")

cAAASvrExtSvrTableLDAPConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 10)
)
cAAASvrExtSvrTableLDAPConfGroup.setObjects(
    ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerRootDN")
)
if mibBuilder.loadTexts:
    cAAASvrExtSvrTableLDAPConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtSvrTableLDAPConfGroup.setDescription("A collection of objects for AAA Server using LDAP protocol.")

cAAASvrExtSvrGroupLDAPConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 11)
)
cAAASvrExtSvrGroupLDAPConfGroup.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpLDAPBaseDN"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpLDAPFilterUser"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrGrpLDAPUserProfile"))
)
if mibBuilder.loadTexts:
    cAAASvrExtSvrGroupLDAPConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtSvrGroupLDAPConfGroup.setDescription("A collection of objects for LDAP Server Group configuration.")

cAAASvrExtSvrMonitorConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 2, 12)
)
cAAASvrExtSvrMonitorConfGroup.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerIdleTime"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerTestUser"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAAServerTestPassword"))
)
if mibBuilder.loadTexts:
    cAAASvrExtSvrMonitorConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAAASvrExtSvrMonitorConfGroup.setDescription("A collection of objects for configuring AAA Server monitoring.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAAAServerMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 1, 1)
)
ciscoAAAServerMIBCompliance.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtGenericConfGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrTableConfGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtProtoParamConfigGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrGroupConfGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtAppSvrGroupConfGroup"))
)
if mibBuilder.loadTexts:
    ciscoAAAServerMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAAAServerMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-AAA-SERVER-EXT-MIB.")

ciscoAAAServerMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 1, 2)
)
ciscoAAAServerMIBCompliance1.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtGenericConfGroup1"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrTableConfGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtProtoParamConfigGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrGroupConfGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtAppSvrGroupConfGroup"))
)
if mibBuilder.loadTexts:
    ciscoAAAServerMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAAAServerMIBCompliance1.setDescription("The compliance statement for entities which implement the CISCO-AAA-SERVER-EXT-MIB.")

ciscoAAAServerMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 367, 2, 1, 3)
)
ciscoAAAServerMIBCompliance2.setObjects(
      *(("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtGenericConfGroup1"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrTableConfGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtProtoParamConfigGroup1"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrGroupConfGroup2"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtAppSvrGroupConfGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrTableLDAPConfGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrGroupLDAPConfGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtSvrMonitorConfGroup"),
        ("CISCO-AAA-SERVER-EXT-MIB", "cAAASvrExtGenericConfGroup2"))
)
if mibBuilder.loadTexts:
    ciscoAAAServerMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAAAServerMIBCompliance2.setDescription("The compliance statement for entities which implement the CISCO-AAA-SERVER-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-AAA-SERVER-EXT-MIB",
    **{"CiscoAAAServerKeyEncrType": CiscoAAAServerKeyEncrType,
       "ciscoAAAServerExtMIB": ciscoAAAServerExtMIB,
       "ciscoAAASvrExtMIBObjects": ciscoAAASvrExtMIBObjects,
       "cAAASvrExtGenericConfig": cAAASvrExtGenericConfig,
       "cAAASvrExtLocalAccLogMaxSize": cAAASvrExtLocalAccLogMaxSize,
       "cAAASvrExtSvrGrpSvrListMaxEnt": cAAASvrExtSvrGrpSvrListMaxEnt,
       "cAAASvrExtAppToSvrGrpMaxEnt": cAAASvrExtAppToSvrGrpMaxEnt,
       "cAAASvrExtClearAccLog": cAAASvrExtClearAccLog,
       "cAAALoginAuthTypeMSCHAP": cAAALoginAuthTypeMSCHAP,
       "cAAASvrExtSvrTableConfig": cAAASvrExtSvrTableConfig,
       "cAAASvrExtConfigTable": cAAASvrExtConfigTable,
       "cAAASvrExtConfigEntry": cAAASvrExtConfigEntry,
       "cAAAServerAddrType": cAAAServerAddrType,
       "cAAAServerAddr": cAAAServerAddr,
       "cAAAServerKeyEncrType": cAAAServerKeyEncrType,
       "cAAAServerDeadTime": cAAAServerDeadTime,
       "cAAAServerTimeOut": cAAAServerTimeOut,
       "cAAAServerRetransmits": cAAAServerRetransmits,
       "cAAAServerRootDN": cAAAServerRootDN,
       "cAAAServerIdleTime": cAAAServerIdleTime,
       "cAAAServerTestUser": cAAAServerTestUser,
       "cAAAServerTestPassword": cAAAServerTestPassword,
       "cAAASvrExtProtoParamConfig": cAAASvrExtProtoParamConfig,
       "cAAASvrExtProtocolParamTable": cAAASvrExtProtocolParamTable,
       "cAAASvrExtProtocolParamEntry": cAAASvrExtProtocolParamEntry,
       "cAAAServerProtocol": cAAAServerProtocol,
       "cAAAServerProtoAuthKey": cAAAServerProtoAuthKey,
       "cAAAServerProtoKeyEncrType": cAAAServerProtoKeyEncrType,
       "cAAAServerProtoDeadTime": cAAAServerProtoDeadTime,
       "cAAAServerProtoTimeOut": cAAAServerProtoTimeOut,
       "cAAAServerProtoRetransmits": cAAAServerProtoRetransmits,
       "cAAAServerProtoSvrTableMaxEnt": cAAAServerProtoSvrTableMaxEnt,
       "cAAAServerProtoDirectedReq": cAAAServerProtoDirectedReq,
       "cAAASvrExtSvrGrpConfig": cAAASvrExtSvrGrpConfig,
       "cAAASvrExtSvrGrpConfigTable": cAAASvrExtSvrGrpConfigTable,
       "cAAASvrExtSvrGrpConfigEntry": cAAASvrExtSvrGrpConfigEntry,
       "cAAASvrGrpIndex": cAAASvrGrpIndex,
       "cAAASvrGrpName": cAAASvrGrpName,
       "cAAASvrGrpProtocol": cAAASvrGrpProtocol,
       "cAAAServerList": cAAAServerList,
       "cAAASvrGrpConfigRowStatus": cAAASvrGrpConfigRowStatus,
       "cAAASvrGrpConfigDeadTime": cAAASvrGrpConfigDeadTime,
       "cAAASvrExtSvrGrpLDAPConfigTable": cAAASvrExtSvrGrpLDAPConfigTable,
       "cAAASvrExtSvrGrpLDAPConfigEntry": cAAASvrExtSvrGrpLDAPConfigEntry,
       "cAAASvrGrpLDAPBaseDN": cAAASvrGrpLDAPBaseDN,
       "cAAASvrGrpLDAPFilterUser": cAAASvrGrpLDAPFilterUser,
       "cAAASvrGrpLDAPUserProfile": cAAASvrGrpLDAPUserProfile,
       "cAAASvrExtAppSvrGrpMapConfig": cAAASvrExtAppSvrGrpMapConfig,
       "cAAASvrExtAppSvrGrpConfigTable": cAAASvrExtAppSvrGrpConfigTable,
       "cAAASvrExtAppSvrGrpConfigEntry": cAAASvrExtAppSvrGrpConfigEntry,
       "cAAAApplicationType": cAAAApplicationType,
       "cAAAApplicationSubType": cAAAApplicationSubType,
       "cAAAFunction": cAAAFunction,
       "cAAASvrGrpLocal": cAAASvrGrpLocal,
       "cAAASvrGrpTrivial": cAAASvrGrpTrivial,
       "cAAASvrGrpList": cAAASvrGrpList,
       "ciscoAAASvrExtMIBConformance": ciscoAAASvrExtMIBConformance,
       "ciscoAAASvrExtMIBCompliances": ciscoAAASvrExtMIBCompliances,
       "ciscoAAAServerMIBCompliance": ciscoAAAServerMIBCompliance,
       "ciscoAAAServerMIBCompliance1": ciscoAAAServerMIBCompliance1,
       "ciscoAAAServerMIBCompliance2": ciscoAAAServerMIBCompliance2,
       "ciscoAAASvrExtMIBGroups": ciscoAAASvrExtMIBGroups,
       "cAAASvrExtGenericConfGroup": cAAASvrExtGenericConfGroup,
       "cAAASvrExtSvrTableConfGroup": cAAASvrExtSvrTableConfGroup,
       "cAAASvrExtProtoParamConfigGroup": cAAASvrExtProtoParamConfigGroup,
       "cAAASvrExtSvrGroupConfGroup": cAAASvrExtSvrGroupConfGroup,
       "cAAASvrExtAppSvrGroupConfGroup": cAAASvrExtAppSvrGroupConfGroup,
       "cAAASvrExtGenericConfGroup1": cAAASvrExtGenericConfGroup1,
       "cAAASvrExtGenericConfGroup2": cAAASvrExtGenericConfGroup2,
       "cAAASvrExtSvrGroupConfGroup2": cAAASvrExtSvrGroupConfGroup2,
       "cAAASvrExtProtoParamConfigGroup1": cAAASvrExtProtoParamConfigGroup1,
       "cAAASvrExtSvrTableLDAPConfGroup": cAAASvrExtSvrTableLDAPConfGroup,
       "cAAASvrExtSvrGroupLDAPConfGroup": cAAASvrExtSvrGroupLDAPConfGroup,
       "cAAASvrExtSvrMonitorConfGroup": cAAASvrExtSvrMonitorConfGroup}
)
