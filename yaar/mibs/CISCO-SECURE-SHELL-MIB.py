# SNMP MIB module (CISCO-SECURE-SHELL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SECURE-SHELL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:26 2026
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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoSecureShellMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 339)
)
if mibBuilder.loadTexts:
    ciscoSecureShellMIB.setRevisions(
        ("2005-06-01 00:00",
         "2004-04-05 00:00",
         "2003-09-18 00:00",
         "2002-10-05 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSecureShellMIB.setLastUpdated("200506010000Z")
if mibBuilder.loadTexts:
    ciscoSecureShellMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSecureShellMIB.setContactInfo("Cisco Systems Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSecureShellMIB.setDescription("MIB module for displaying and configuring accounting and Secure Shell (SSH) related features in a device. SSH is a program to log into another computer over a network, to execute commands in a remote machine and to move files from one machine to another. It provides strong authentication and secure communications over unsecure channels. For more information on SSH, please refer to IETF draft, draft-ietf-tls-ssh-00.txt.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CssVersions(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("v1", 0),
          ("v2", 1))
    )
    if mibBuilder.loadTexts:
        description = "An indication of the Secure Shell protocol versions supported or enabled on the device."


# MIB Managed Objects in the order of their OIDs

_CiscoSecureShellMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSecureShellMIBObjects = _CiscoSecureShellMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1)
)
_CssConfiguration_ObjectIdentity = ObjectIdentity
cssConfiguration = _CssConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1)
)


class _CssServiceActivation_Type(TruthValue):
    """Custom type cssServiceActivation based on TruthValue"""
    defaultValue = 2


_CssServiceActivation_Type.__name__ = "TruthValue"
_CssServiceActivation_Object = MibScalar
cssServiceActivation = _CssServiceActivation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 1),
    _CssServiceActivation_Type()
)
cssServiceActivation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssServiceActivation.setStatus("current")
if mibBuilder.loadTexts:
    cssServiceActivation.setDescription("Enables or disables the Secure Shell (SSH) service on the device. ")
_CssKeyTable_Object = MibTable
cssKeyTable = _CssKeyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cssKeyTable.setStatus("current")
if mibBuilder.loadTexts:
    cssKeyTable.setDescription("cssKeyTable is a table that lets the user configure the SSH keys")
_CssKeyEntry_Object = MibTableRow
cssKeyEntry = _CssKeyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 2, 1)
)
cssKeyEntry.setIndexNames(
    (0, "CISCO-SECURE-SHELL-MIB", "cssKeyIndex"),
)
if mibBuilder.loadTexts:
    cssKeyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssKeyEntry.setDescription("A SSH key table entry. The index specifies which protocol the user wants to generate the key for. To create the key for a protocol (for the first time), following steps are to be taken by the Network Management System. 1. Choose the Protocol, by specifying the cssKeyIndex 2. Choose nbits, by specifying the cssKeyNBits value 3. cssKeyRowStatus as createAndGo (4) To delete the key for a protocol, following steps are to be taken by the Network Management System 1. Choose the Protocol, by specifying the cssKeyIndex 2. cssKeyRowStatus as destroy (6) To overwrite the existing key for a protocol 1. Choose the Protocol, by specifying the cssKeyIndex 2. Choose the nbits, by specifying the cssKeyNBits value 3. cssKeyOverWrite as true(1).")


class _CssKeyIndex_Type(Integer32):
    """Custom type cssKeyIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("rsa", 1),
          ("rsa1", 2),
          ("dsa", 3))
    )


_CssKeyIndex_Type.__name__ = "Integer32"
_CssKeyIndex_Object = MibTableColumn
cssKeyIndex = _CssKeyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 2, 1, 1),
    _CssKeyIndex_Type()
)
cssKeyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssKeyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cssKeyIndex.setDescription("The SSH Protocol Identifier for which this entry pertains to. The protocol can be rsa1, dsa or rsa. rsa - A public-key cryptosystem defined by Rivest, Shamir and Adleman. This is used with version 2 of the SSH. rsa1 - Same as rsa, but this is used with version 1 of the SSH. dsa - Digital Signature Algorithm, a public key cipher used to generate digital signatures.")


class _CssKeyNBits_Type(Integer32):
    """Custom type cssKeyNBits based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(512, 2048),
    )


_CssKeyNBits_Type.__name__ = "Integer32"
_CssKeyNBits_Object = MibTableColumn
cssKeyNBits = _CssKeyNBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 2, 1, 2),
    _CssKeyNBits_Type()
)
cssKeyNBits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssKeyNBits.setStatus("current")
if mibBuilder.loadTexts:
    cssKeyNBits.setDescription("The number of bits provided to generate the key. This determines the length of the kestring generated by the SSH. This object cannot be modified while this row is active, unless the associated cssKeyOverWrite object is set to True in the same Set PDU.")
_CssKeyOverWrite_Type = TruthValue
_CssKeyOverWrite_Object = MibTableColumn
cssKeyOverWrite = _CssKeyOverWrite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 2, 1, 3),
    _CssKeyOverWrite_Type()
)
cssKeyOverWrite.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssKeyOverWrite.setStatus("current")
if mibBuilder.loadTexts:
    cssKeyOverWrite.setDescription("This object specifies whether an existing key for the protocol should be overwritten with a new key. No action is taken if this object is set to 'false'. The value of this object when read is always 'false'.")
_CssKeyLastCreationTime_Type = TimeStamp
_CssKeyLastCreationTime_Object = MibTableColumn
cssKeyLastCreationTime = _CssKeyLastCreationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 2, 1, 4),
    _CssKeyLastCreationTime_Type()
)
cssKeyLastCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssKeyLastCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    cssKeyLastCreationTime.setDescription("The time of the last creation of the key.")
_CssKeyRowStatus_Type = RowStatus
_CssKeyRowStatus_Object = MibTableColumn
cssKeyRowStatus = _CssKeyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 2, 1, 5),
    _CssKeyRowStatus_Type()
)
cssKeyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssKeyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cssKeyRowStatus.setDescription("Status of this row.")


class _CssKeyString_Type(DisplayString):
    """Custom type cssKeyString based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CssKeyString_Type.__name__ = "DisplayString"
_CssKeyString_Object = MibTableColumn
cssKeyString = _CssKeyString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 2, 1, 6),
    _CssKeyString_Type()
)
cssKeyString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssKeyString.setStatus("current")
if mibBuilder.loadTexts:
    cssKeyString.setDescription("The SSH public key string that is generated.")
_CssServiceCapability_Type = CssVersions
_CssServiceCapability_Object = MibScalar
cssServiceCapability = _CssServiceCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 3),
    _CssServiceCapability_Type()
)
cssServiceCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssServiceCapability.setStatus("current")
if mibBuilder.loadTexts:
    cssServiceCapability.setDescription("The object indicates which versions of Secure Shell protocol are supported by the device. If the bit 'v1' is set to 1, it indicates that the device supports SSH protocol version 1. If the bit 'v2' is set to 1, it indicates that the device supports SSH protocol version 2.")
_CssServiceMode_Type = CssVersions
_CssServiceMode_Object = MibScalar
cssServiceMode = _CssServiceMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 4),
    _CssServiceMode_Type()
)
cssServiceMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssServiceMode.setStatus("current")
if mibBuilder.loadTexts:
    cssServiceMode.setDescription("This object specifies which versions of Secure Shell protocol connections that device will accept from Secure Shell clients. If the bit 'v1' is set to 1, the device will accept SSH version 1 connections. If the bit 'v2' is set to 1, the device will accept SSH version 2 connections. At least one of the version bits must be set to 1.")


class _CssKeyGenerationStatus_Type(Integer32):
    """Custom type cssKeyGenerationStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inProgress", 1),
          ("successful", 2),
          ("failed", 3))
    )


_CssKeyGenerationStatus_Type.__name__ = "Integer32"
_CssKeyGenerationStatus_Object = MibScalar
cssKeyGenerationStatus = _CssKeyGenerationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 1, 5),
    _CssKeyGenerationStatus_Type()
)
cssKeyGenerationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssKeyGenerationStatus.setStatus("current")
if mibBuilder.loadTexts:
    cssKeyGenerationStatus.setDescription("This object specifies the status of the last key generation request.")
_CssSessionInfo_ObjectIdentity = ObjectIdentity
cssSessionInfo = _CssSessionInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 2)
)
_CssSessionTable_Object = MibTable
cssSessionTable = _CssSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cssSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    cssSessionTable.setDescription("Table to list detailed information about existing Secure Shell sessions on the device.")
_CssSessionEntry_Object = MibTableRow
cssSessionEntry = _CssSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 2, 1, 1)
)
cssSessionEntry.setIndexNames(
    (0, "CISCO-SECURE-SHELL-MIB", "cssSessionID"),
)
if mibBuilder.loadTexts:
    cssSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssSessionEntry.setDescription("An entry in the cssSessionTable, that provides detailed information about all the existing SSH sessions on the device. An entry will be created for every SSH session established on the device. The entry will be removed upon termination of the SSH session.")
_CssSessionID_Type = Unsigned32
_CssSessionID_Object = MibTableColumn
cssSessionID = _CssSessionID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 2, 1, 1, 1),
    _CssSessionID_Type()
)
cssSessionID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssSessionID.setStatus("current")
if mibBuilder.loadTexts:
    cssSessionID.setDescription("An arbitrary index that uniquely identifies a Secure Shell Session")


class _CssSessionVersion_Type(Integer32):
    """Custom type cssSessionVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("one", 1),
          ("two", 2))
    )


_CssSessionVersion_Type.__name__ = "Integer32"
_CssSessionVersion_Object = MibTableColumn
cssSessionVersion = _CssSessionVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 2, 1, 1, 2),
    _CssSessionVersion_Type()
)
cssSessionVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssSessionVersion.setStatus("current")
if mibBuilder.loadTexts:
    cssSessionVersion.setDescription("The object indicates the version of Secure Shell used by this session.")


class _CssSessionState_Type(Integer32):
    """Custom type cssSessionState based on Integer32"""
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
        *(("sshSessionVersionOk", 1),
          ("sshSessionKeysExchanged", 2),
          ("sshSessionAuthenticated", 3),
          ("sshSessionOpen", 4),
          ("sshSessionDisconnecting", 5),
          ("sshSessionDisconnected", 6),
          ("sshSessionClosed", 7))
    )


_CssSessionState_Type.__name__ = "Integer32"
_CssSessionState_Object = MibTableColumn
cssSessionState = _CssSessionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 2, 1, 1, 3),
    _CssSessionState_Type()
)
cssSessionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssSessionState.setStatus("current")
if mibBuilder.loadTexts:
    cssSessionState.setDescription("The object indicates the current state of Secure Shell Session. The state sshSessionVersionOk(1) indicates that server and client versions of SSH are exchanged and are compatible. The state sshSessionKeysExchanged(2) indicates that key exchange has been completed. The state sshSessionAuthenticated(3) indicates that the client has been successfully authenticated. The state sshSessionOpen(4) indicates that the session has been successfully opened. The state sshSessionDisconnecting(5) indicates that the session disconnection has begun. The state sshSessionDisconnected(6) indicates that the session has been disconnected. The state sshSessionClosed(7) indicates that the session has closed.")
_CssSessionPID_Type = Unsigned32
_CssSessionPID_Object = MibTableColumn
cssSessionPID = _CssSessionPID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 2, 1, 1, 4),
    _CssSessionPID_Type()
)
cssSessionPID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssSessionPID.setStatus("current")
if mibBuilder.loadTexts:
    cssSessionPID.setDescription("The object indicates the process ID of the process serving this SSH session on the device.")
_CssSessionUserID_Type = SnmpAdminString
_CssSessionUserID_Object = MibTableColumn
cssSessionUserID = _CssSessionUserID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 2, 1, 1, 5),
    _CssSessionUserID_Type()
)
cssSessionUserID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssSessionUserID.setStatus("current")
if mibBuilder.loadTexts:
    cssSessionUserID.setDescription("The object indicates user name associated with this SSH session.")
_CssSessionHostAddrType_Type = InetAddressType
_CssSessionHostAddrType_Object = MibTableColumn
cssSessionHostAddrType = _CssSessionHostAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 2, 1, 1, 6),
    _CssSessionHostAddrType_Type()
)
cssSessionHostAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssSessionHostAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cssSessionHostAddrType.setDescription("This object describes the type of Internet address used by host associated with this SSH session.")
_CssSessionHostAddr_Type = InetAddress
_CssSessionHostAddr_Object = MibTableColumn
cssSessionHostAddr = _CssSessionHostAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 1, 2, 1, 1, 7),
    _CssSessionHostAddr_Type()
)
cssSessionHostAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssSessionHostAddr.setStatus("current")
if mibBuilder.loadTexts:
    cssSessionHostAddr.setDescription("The object indicates the Internet address of the host associated with this SSH session.")
_CiscoSecureShellMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSecureShellMIBConformance = _CiscoSecureShellMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2)
)
_CiscoSecureShellMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSecureShellMIBCompliances = _CiscoSecureShellMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 1)
)
_CiscoSecureShellMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSecureShellMIBGroups = _CiscoSecureShellMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 2)
)

# Managed Objects groups

cssConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 2, 1)
)
cssConfigurationGroup.setObjects(
      *(("CISCO-SECURE-SHELL-MIB", "cssServiceActivation"),
        ("CISCO-SECURE-SHELL-MIB", "cssKeyNBits"),
        ("CISCO-SECURE-SHELL-MIB", "cssKeyOverWrite"),
        ("CISCO-SECURE-SHELL-MIB", "cssKeyLastCreationTime"),
        ("CISCO-SECURE-SHELL-MIB", "cssKeyRowStatus"))
)
if mibBuilder.loadTexts:
    cssConfigurationGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cssConfigurationGroup.setDescription("A collection of objects for SSH configuration.")

cssConfigurationGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 2, 2)
)
cssConfigurationGroupRev1.setObjects(
      *(("CISCO-SECURE-SHELL-MIB", "cssServiceActivation"),
        ("CISCO-SECURE-SHELL-MIB", "cssKeyNBits"),
        ("CISCO-SECURE-SHELL-MIB", "cssKeyOverWrite"),
        ("CISCO-SECURE-SHELL-MIB", "cssKeyLastCreationTime"),
        ("CISCO-SECURE-SHELL-MIB", "cssKeyString"),
        ("CISCO-SECURE-SHELL-MIB", "cssKeyRowStatus"))
)
if mibBuilder.loadTexts:
    cssConfigurationGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cssConfigurationGroupRev1.setDescription("A collection of objects for SSH configuration.")

cssServiceModeCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 2, 3)
)
cssServiceModeCfgGroup.setObjects(
      *(("CISCO-SECURE-SHELL-MIB", "cssServiceCapability"),
        ("CISCO-SECURE-SHELL-MIB", "cssServiceMode"))
)
if mibBuilder.loadTexts:
    cssServiceModeCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    cssServiceModeCfgGroup.setDescription("A collection of objects for SSH mode configuration.")

cssSessionInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 2, 4)
)
cssSessionInfoGroup.setObjects(
      *(("CISCO-SECURE-SHELL-MIB", "cssSessionVersion"),
        ("CISCO-SECURE-SHELL-MIB", "cssSessionState"),
        ("CISCO-SECURE-SHELL-MIB", "cssSessionPID"),
        ("CISCO-SECURE-SHELL-MIB", "cssSessionUserID"),
        ("CISCO-SECURE-SHELL-MIB", "cssSessionHostAddrType"),
        ("CISCO-SECURE-SHELL-MIB", "cssSessionHostAddr"))
)
if mibBuilder.loadTexts:
    cssSessionInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cssSessionInfoGroup.setDescription("A collection of objects to display SSH session related information.")

cssConfigurationGroupSupp1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 2, 5)
)
cssConfigurationGroupSupp1.setObjects(
    ("CISCO-SECURE-SHELL-MIB", "cssKeyGenerationStatus")
)
if mibBuilder.loadTexts:
    cssConfigurationGroupSupp1.setStatus("current")
if mibBuilder.loadTexts:
    cssConfigurationGroupSupp1.setDescription("A collection of objects for SSH configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSecureShellMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 1, 1)
)
ciscoSecureShellMIBCompliance.setObjects(
    ("CISCO-SECURE-SHELL-MIB", "cssConfigurationGroup")
)
if mibBuilder.loadTexts:
    ciscoSecureShellMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSecureShellMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-SECURE-SHELL-MIB.")

ciscoSecureShellMIBComplianceRv1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 1, 2)
)
ciscoSecureShellMIBComplianceRv1.setObjects(
    ("CISCO-SECURE-SHELL-MIB", "cssConfigurationGroupRev1")
)
if mibBuilder.loadTexts:
    ciscoSecureShellMIBComplianceRv1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSecureShellMIBComplianceRv1.setDescription("The compliance statement for entities which implement the CISCO-SECURITY-MIB.")

ciscoSecureShellMIBComplianceRv2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 1, 3)
)
ciscoSecureShellMIBComplianceRv2.setObjects(
    ("CISCO-SECURE-SHELL-MIB", "cssConfigurationGroupRev1")
)
if mibBuilder.loadTexts:
    ciscoSecureShellMIBComplianceRv2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSecureShellMIBComplianceRv2.setDescription("The compliance statement for entities which implement the CISCO-SECURE-SHELL-MIB.")

ciscoSecureShellMIBComplianceRv3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 339, 2, 1, 4)
)
ciscoSecureShellMIBComplianceRv3.setObjects(
      *(("CISCO-SECURE-SHELL-MIB", "cssConfigurationGroupRev1"),
        ("CISCO-SECURE-SHELL-MIB", "cssConfigurationGroupSupp1"))
)
if mibBuilder.loadTexts:
    ciscoSecureShellMIBComplianceRv3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSecureShellMIBComplianceRv3.setDescription("The compliance statement for entities which implement the CISCO-SECURE-SHELL-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SECURE-SHELL-MIB",
    **{"CssVersions": CssVersions,
       "ciscoSecureShellMIB": ciscoSecureShellMIB,
       "ciscoSecureShellMIBObjects": ciscoSecureShellMIBObjects,
       "cssConfiguration": cssConfiguration,
       "cssServiceActivation": cssServiceActivation,
       "cssKeyTable": cssKeyTable,
       "cssKeyEntry": cssKeyEntry,
       "cssKeyIndex": cssKeyIndex,
       "cssKeyNBits": cssKeyNBits,
       "cssKeyOverWrite": cssKeyOverWrite,
       "cssKeyLastCreationTime": cssKeyLastCreationTime,
       "cssKeyRowStatus": cssKeyRowStatus,
       "cssKeyString": cssKeyString,
       "cssServiceCapability": cssServiceCapability,
       "cssServiceMode": cssServiceMode,
       "cssKeyGenerationStatus": cssKeyGenerationStatus,
       "cssSessionInfo": cssSessionInfo,
       "cssSessionTable": cssSessionTable,
       "cssSessionEntry": cssSessionEntry,
       "cssSessionID": cssSessionID,
       "cssSessionVersion": cssSessionVersion,
       "cssSessionState": cssSessionState,
       "cssSessionPID": cssSessionPID,
       "cssSessionUserID": cssSessionUserID,
       "cssSessionHostAddrType": cssSessionHostAddrType,
       "cssSessionHostAddr": cssSessionHostAddr,
       "ciscoSecureShellMIBConformance": ciscoSecureShellMIBConformance,
       "ciscoSecureShellMIBCompliances": ciscoSecureShellMIBCompliances,
       "ciscoSecureShellMIBCompliance": ciscoSecureShellMIBCompliance,
       "ciscoSecureShellMIBComplianceRv1": ciscoSecureShellMIBComplianceRv1,
       "ciscoSecureShellMIBComplianceRv2": ciscoSecureShellMIBComplianceRv2,
       "ciscoSecureShellMIBComplianceRv3": ciscoSecureShellMIBComplianceRv3,
       "ciscoSecureShellMIBGroups": ciscoSecureShellMIBGroups,
       "cssConfigurationGroup": cssConfigurationGroup,
       "cssConfigurationGroupRev1": cssConfigurationGroupRev1,
       "cssServiceModeCfgGroup": cssServiceModeCfgGroup,
       "cssSessionInfoGroup": cssSessionInfoGroup,
       "cssConfigurationGroupSupp1": cssConfigurationGroupSupp1}
)
